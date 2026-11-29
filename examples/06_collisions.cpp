#include <iostream>
#include <unordered_set>

// Учебный хеш: все ключи попадают в одну корзину.
struct ConstantHash {
    std::size_t operator()(int) const noexcept {
        return 0; // Игнорируем ключ: намеренно худшее распределение.
    }
};
struct CountEqual {
    inline static std::size_t calls = 0;
    bool operator()(int a, int b) const noexcept {
        ++calls; // Считаем фактическую работу предиката равенства.
        return a == b;
    }
};

int main() {
    // Коллизия не означает равенство: все разные ключи сохраняются.
    for (int n : {8, 32, 128, 512}) {
        std::unordered_set<int, ConstantHash, CountEqual> keys;
        keys.reserve(n);
        for (int i = 0; i < n; ++i) {
            keys.insert(i);
        }

        // Сбрасываем счётчик после вставок: измеряем только поиск.
        CountEqual::calls = 0;
        const bool found = keys.find(-1) != keys.end(); // Заведомый промах.
        std::cout << "N=" << n << " bucket_size=" << keys.bucket_size(keys.bucket(0))
                  << " equal_calls=" << CountEqual::calls << " found=" << found << '\n';
    }
}
