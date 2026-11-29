#include <array>
#include <cstdint>
#include <iostream>
#include <string_view>
#include <vector>

// Две функции корректны, но первая игнорирует почти весь ключ.
struct FirstCharHash {
    std::uint64_t operator()(std::string_view key) const {
        if (key.empty()) {
            return 0;
        }

        return static_cast<unsigned char>(key.front());
    }
};

// Учебный полиномиальный хеш: учитываем каждый символ.
// Это не реализация std::hash и не универсально лучший хеш.
struct AllCharsHash {
    std::uint64_t operator()(std::string_view key) const {
        std::uint64_t h = 0;

        for (unsigned char c : key) {
            h = h * 31 + c;
        }

        return h;
    }
};

constexpr std::size_t B = 11;
using Table = std::array<std::vector<std::string_view>, B>;
constexpr std::array<std::string_view, 8> keys{
    "SKU-101", "SKU-102", "SKU-103", "SKU-201",
    "SKU-202", "SKU-203", "SKU-301", "SKU-302"
};

// Для обеих функций одинаковое число корзин и одинаковые ключи.
// В учебной таблице индекс = hash % B, цепочка — vector ключей.
template<class Hash>
void experiment(const char* title, Hash hash) {
    Table buckets;

    std::cout << '\n' << title << '\n';
    for (auto key : keys) {
        const auto h = hash(key);
        const auto index = h % B;
        buckets[index].push_back(key);

        std::cout << key << " -> hash " << h
                  << " -> bucket " << index << '\n';
    }

    std::size_t longest = 0;
    for (std::size_t i = 0; i < B; ++i) {
        std::cout << "bucket " << i << ':';
        for (auto key : buckets[i]) {
            std::cout << ' ' << key;
        }
        std::cout << '\n';

        if (buckets[i].size() > longest) {
            longest = buckets[i].size();
        }
    }

    // Ищем последний вставленный ключ. Считаем только сравнения ключей.
    const auto query = keys.back();
    std::size_t comparisons = 0;
    for (auto candidate : buckets[hash(query) % B]) {
        ++comparisons;
        if (candidate == query) {
            break;
        }
    }

    std::cout << "max bucket size: " << longest << '\n';
    std::cout << "find " << query << ": " << comparisons
              << " key comparison(s)\n";
}

int main() {
    experiment("First character only", FirstCharHash{});
    experiment("All characters", AllCharsHash{});
}
