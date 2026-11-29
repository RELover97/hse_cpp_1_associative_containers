#include <array>
#include <iostream>
#include <vector>

int main() {
    // Семь корзин; в каждой — отдельная группа ключей.
    std::array<std::vector<int>, 7> buckets;
    for (int key : {10, 17, 24, 17, 5}) {
        // Учебный хеш h(k)=k, индекс — остаток от деления.
        auto& bucket = buckets[key % buckets.size()];
        bool found = false;

        // Сравниваем только элементы нужной корзины, не всей таблицы.
        for (int existing : bucket) {
            if (existing == key) {
                found = true;
                break;
            }
        }

        if (!found) {
            bucket.push_back(key); // Разные ключи в одной корзине допустимы.
        }
    }

    for (std::size_t i = 0; i < buckets.size(); ++i) {
        std::cout << i << ':';
        for (int key : buckets[i]) {
            std::cout << ' ' << key;
        }

        std::cout << '\n';
    }
}
