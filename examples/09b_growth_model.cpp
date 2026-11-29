#include <iostream>

int main() {
    // Модель стоимости роста: начальная ёмкость 1, при заполнении удваиваем.
    // 1 шаг за новый ключ и по 1 за перераспределение каждого старого.
    // Это НЕ реализация unordered_set, а счётчик работы в учебной модели.
    int capacity = 1;
    int size = 0;
    int total = 0;
    std::cout << "insert capacity old_items cost total\n";
    for (int key = 1; key <= 16; ++key) {
        int moved = 0;
        if (size == capacity) {
            moved = size;
            capacity *= 2;
        }

        ++size;
        const int cost = 1 + moved;
        total += cost;
        std::cout << key << ' ' << capacity << ' ' << moved << ' '
                  << cost << ' ' << total << '\n';
    }

    std::cout << "Total: " << total << ", per insert: " << double(total) / size << '\n';
}
