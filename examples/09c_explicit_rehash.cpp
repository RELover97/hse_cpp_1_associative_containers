#include <iostream>
#include <unordered_set>

void show(const std::unordered_set<int>& keys) {
    std::cout << "N=" << keys.size() << ", B=" << keys.bucket_count()
              << ", load=" << keys.load_factor() << '\n';
    for (int key : {10, 17, 24}) {
        std::cout << key << " -> bucket " << keys.bucket(key) << '\n';
    }
}

int main() {
    std::unordered_set<int> keys{10, 17, 24};
    show(keys);

    // Запрашиваем больше корзин. Элементы остаются, меняется индекс.
    keys.rehash(keys.bucket_count() * 2);
    show(keys);

    // reserve(n) рассчитывает число корзин из n и max_load_factor.
    keys.max_load_factor(0.5f);
    keys.reserve(100);
    show(keys);
}
