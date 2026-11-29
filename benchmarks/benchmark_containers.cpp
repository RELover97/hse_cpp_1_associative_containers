#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <map>
#include <random>
#include <set>
#include <stdexcept>
#include <string>
#include <type_traits>
#include <unordered_map>
#include <unordered_set>
#include <vector>

using Key = std::uint32_t;
using Clock = std::chrono::steady_clock;
using OrderedMap = std::map<Key, Key>;
using HashMap = std::unordered_map<Key, Key>;
using OrderedSet = std::set<Key>;
using HashSet = std::unordered_set<Key>;

// Одинаковый набор уникальных ключей для всех контейнеров.
// Нечётный множитель задаёт биекцию по модулю 2^32; переполнение unsigned допустимо.
Key make_key(Key i) {
    return i * Key{2654435761u};
}

template<class F>
double ns_per_op(std::size_t n, F action) {
    // Измеряем серию из n операций: одна операция слишком короткая.
    const auto start = Clock::now();
    action();
    const auto end = Clock::now();
    return std::chrono::duration<double, std::nano>(end - start).count() / n;
}

struct Sample {
    double insert, hit, miss, traversal, erase;
    std::size_t buckets;
    std::uint64_t checksum;
};

template<class Container>
Sample run(const std::vector<Key>& keys, const std::vector<Key>& queries,
           const std::vector<Key>& misses) {
    constexpr bool hashed = std::is_same_v<Container, HashMap> || std::is_same_v<Container, HashSet>;
    constexpr bool mapped = std::is_same_v<Container, OrderedMap> || std::is_same_v<Container, HashMap>;
    Container c;
    const auto n = keys.size();
    Sample s{};

    // Все четыре контейнера начинаем с пустого состояния.
    // Автоматический rehash входит в стоимость вставки.
    s.insert = ns_per_op(n, [&] {
        for (auto key : keys) {
            if constexpr (mapped) {
                c.emplace(key, key); // Для словаря вставляем ключ и значение.
            } else {
                c.insert(key); // Для множества достаточно ключа.
            }
        }
    });

    if constexpr (hashed) {
        s.buckets = c.bucket_count();
    }
    if (c.size() != n) {
        throw std::runtime_error("wrong size");
    }

    std::size_t hits = 0, missed = 0, removed = 0;
    std::uint64_t hit_sum = 0, walk_sum = 0;

    // Успешные запросы: ключи уже присутствуют.
    s.hit = ns_per_op(n, [&] {
        for (auto key : queries) {
            auto it = c.find(key);
            if (it != c.end()) {
                ++hits;
                if constexpr (mapped) {
                    hit_sum += it->second;
                } else {
                    hit_sum += *it;
                }
            }
        }
    });

    // Отдельно измеряем поиск заведомо отсутствующих ключей.
    s.miss = ns_per_op(n, [&] {
        for (auto key : misses) {
            missed += (c.find(key) == c.end());
        }
    });

    s.traversal = ns_per_op(n, [&] {
        for (const auto& item : c) {
            if constexpr (mapped) {
                walk_sum += item.second;
            } else {
                walk_sum += item;
            }
        }
    });

    // Удаляем по ключу: поиск входит в стоимость операции.
    s.erase = ns_per_op(n, [&] {
        for (auto key : queries) {
            removed += c.erase(key);
        }
    });

    // Результаты используются: оптимизатор не может просто выкинуть поиск/обход.
    if (hits != n || missed != n || removed != n || !c.empty() || hit_sum != walk_sum) {
        throw std::runtime_error("wrong benchmark result");
    }
    s.checksum = hit_sum + walk_sum + hits + missed + removed;
    return s;
}

double median(std::vector<double> xs) {
    // sort упорядочивает замеры, чтобы выбрать центральное значение.
    // Этот вызов находится вне измеряемых интервалов.
    std::sort(xs.begin(), xs.end());
    const auto i = xs.size()/2;
    return xs.size()%2 ? xs[i] : (xs[i-1]+xs[i])/2;
}

template<class C>
void measure(const char* name, const std::vector<Key>& keys, const std::vector<Key>& queries,
             const std::vector<Key>& misses, int repeats) {
    // Один прогрев, затем несколько независимых построений.
    (void)run<C>(keys, queries, misses);
    std::vector<Sample> samples;
    for (int i = 0; i < repeats; ++i) {
        samples.push_back(run<C>(keys, queries, misses));
    }
    auto med = [&](double Sample::* field) {
        std::vector<double> values;
        for (const auto& s : samples) {
            // field — указатель на поле Sample, выбирает нужную метрику.
            values.push_back(s.*field);
        }
        return median(values);
    };
    const auto& s = samples.front(); // Число корзин и контрольная сумма первого прогона.
    std::cout << name << ',' << keys.size() << ',' << med(&Sample::insert) << ','
              << med(&Sample::hit) << ',' << med(&Sample::miss) << ',' << med(&Sample::traversal)
              << ',' << med(&Sample::erase) << ',' << s.buckets << ',' << s.checksum << '\n';
}

int main(int argc, char** argv) {
    try {
        const int max_n = argc > 1 ? std::stoi(argv[1]) : 262144;
        const int repeats = argc > 2 ? std::stoi(argv[2]) : 3;
        if (max_n < 1 || max_n > 1048576 || repeats < 1 || repeats > 15) {
            throw std::runtime_error("usage: benchmark_containers [max_n:1..1048576] [repeats:1..15]");
        }
        std::cout << "container,n,insert_ns,hit_ns,miss_ns,walk_ns,erase_ns,buckets,checksum\n";
        std::vector<int> sizes;
        // Геометрическая сетка N: удобно наблюдать рост сложности.
        for (int n = 1024; n < max_n; n *= 4) {
            sizes.push_back(n);
        }
        sizes.push_back(max_n);
        for (int n : sizes) {
            std::vector<Key> keys, misses;
            for (int i = 0; i < n; ++i) {
                keys.push_back(make_key(static_cast<Key>(i)));
                misses.push_back(make_key(static_cast<Key>(i+n)));
            }
            std::mt19937 rng(42); // Детерминированный порядок; генерация вне замеров.
            // shuffle перемешивает порядок, не изменяя множество ключей.
            std::shuffle(keys.begin(), keys.end(), rng);
            auto queries = keys;
            std::shuffle(queries.begin(), queries.end(), rng);
            std::shuffle(misses.begin(), misses.end(), rng);
            measure<OrderedSet>("set", keys, queries, misses, repeats);
            measure<HashSet>("unordered_set", keys, queries, misses, repeats);
            measure<OrderedMap>("map", keys, queries, misses, repeats);
            measure<HashMap>("unordered_map", keys, queries, misses, repeats);
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
