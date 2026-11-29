#include <iostream>
#include <cstddef>

// Учебная хеш-таблица использует две независимые операции:
// 1. Получить хеш ключа. 2. Превратить хеш в номер корзины.
std::size_t identity_hash(int key) {
    return static_cast<std::size_t>(key);
}

std::size_t last_digit_hash(int key) {
    return static_cast<std::size_t>(key % 10);
}

void show_pair(int first, int second, std::size_t buckets,
               std::size_t (*hash)(int)) {
    const auto h1 = hash(first);
    const auto h2 = hash(second);

    const auto b1 = h1 % buckets;
    const auto b2 = h2 % buckets;

    std::cout << "B=" << buckets << ": "
              << first << " -> hash " << h1 << " -> bucket " << b1
              << "; "
              << second << " -> hash " << h2 << " -> bucket " << b2
              << '\n';
}

int main() {
    // Разные хеши, но одна корзина: ограничено количество корзин.
    show_pair(10, 17, 7, identity_hash);
    // Меняем только число корзин; эта коллизия исчезает.
    show_pair(10, 17, 11, identity_hash);

    std::cout << '\n';

    // Одинаковые хеши: изменение количества корзин не разделит ключи.
    show_pair(10, 20, 7, last_digit_hash);
    show_pair(10, 20, 11, last_digit_hash);
}
