#include <iostream>
#include <set>
#include <unordered_set>
#include <algorithm>
#include <random>
#include <numeric>
#include <vector>
struct CountLess {
    inline static std::size_t calls = 0;
    bool operator()(int a, int b) const noexcept {
        ++calls;
        return a < b;
    }
};
struct CountHash {
    inline static std::size_t calls = 0;
    std::size_t operator()(int a) const noexcept {
        ++calls;
        return std::hash<int>{}(a);
    }
};
struct CountEqual {
    inline static std::size_t calls = 0;
    bool operator()(int a, int b) const noexcept {
        ++calls;
        return a == b;
    }
};
int main() {
    for (int n : {128, 1024, 8192, 65536}) {
        std::vector<int> keys(n);

        // iota заполняет 0,1,...; shuffle перемешивает с фиксированным seed.
        // Это подготовка эксперимента, а не операции контейнеров.
        std::iota(keys.begin(), keys.end(), 0);
        std::mt19937 rng(42);
        std::shuffle(keys.begin(), keys.end(), rng);
        std::set<int, CountLess> tree;
        std::unordered_set<int, CountHash, CountEqual> hash;
        hash.reserve(n);

        // Одинаковые ключи в обоих контейнерах.
        for (int k : keys) {
            tree.insert(k);
            hash.insert(k);
        }

        // Не учитываем построение: начинаем считать только поиск.
        CountLess::calls = CountHash::calls = CountEqual::calls = 0;
        std::size_t hits = 0;
        for (int k : keys) {
            hits += tree.find(k) != tree.end();
            hits += hash.find(k) != hash.end();
        }

        std::cout << "N=" << n << " tree less/find=" << double(CountLess::calls)/n
                  << " hash/find=" << double(CountHash::calls)/n
                  << " equal/find=" << double(CountEqual::calls)/n << '\n';

        // Проверяем, что все запросы успешно найдены в обоих контейнерах.
        if (hits != 2 * keys.size()) {
            return 1;
        }
    }
}
