#include <array>
#include <iostream>
#include <optional>

// Учебная таблица фиксированной ёмкости; ключи неотрицательные.
// Удаление и resize намеренно не реализованы.
class LinearProbing {
    // nullopt означает пустой слот, иначе в слоте лежит ключ.
    std::array<std::optional<int>, 7> slots_{};

public:
    bool insert(int key) {
        // Не более одного полного круга: иначе можно зациклиться.
        for (std::size_t step = 0; step < slots_.size(); ++step) {
            // Следующий слот с переходом от конца массива к началу.
            auto i = (static_cast<std::size_t>(key) % slots_.size() + step)
                   % slots_.size();
            if (!slots_[i]) {
                slots_[i] = key;
                return true;
            }

            if (*slots_[i] == key) {
                return false; // Уже есть.
            }
        }

        return false; // Таблица заполнена.
    }

    bool contains(int key) const {
        // Не более одного полного круга: иначе можно зациклиться.
        for (std::size_t step = 0; step < slots_.size(); ++step) {
            // Следующий слот с переходом от конца массива к началу.
            auto i = (static_cast<std::size_t>(key) % slots_.size() + step)
                   % slots_.size();
            if (!slots_[i]) {
                return false; // Корректно, пока нет удаления.
            }

            if (*slots_[i] == key) {
                return true;
            }
        }

        return false; // Не найден после полного круга.
    }

    void print() const {
        for (const auto& slot : slots_) {
            if (slot) {
                std::cout << *slot << ' ';
            } else {
                std::cout << "_ ";
            }
        }

        std::cout << '\n';
    }
};
int main() {
    LinearProbing table;

    // После каждой вставки печатаем состояние таблицы.
    for (int key : {10, 17, 24}) {
        table.insert(key);
        table.print();
    }

    std::cout << std::boolalpha << table.contains(17) << ' ' << table.contains(31) << '\n';
}
