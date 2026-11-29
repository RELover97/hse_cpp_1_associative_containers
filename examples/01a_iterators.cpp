#include <iostream>
#include <map>
#include <set>
#include <string>

int main() {
    std::set<int> numbers{30, 10, 20};

    // begin — первая позиция, end — позиция за последним элементом.
    // *it читает текущий ключ, ++it переходит к следующему.
    for (auto it = numbers.begin(); it != numbers.end(); ++it) {
        std::cout << *it << '\n';
    }

    std::map<int, std::string> rooms{{101, "Anna"}, {205, "Boris"}};
    auto it = rooms.find(205);
    if (it != rooms.end()) {
        // Итератор map указывает на пару: first — ключ, second — значение.
        std::cout << it->first << ": " << it->second << '\n';
        it->second = "Daria"; // Значение менять можно, ключ — нельзя.
    }

    // end() не указывает на существующий элемент — *end() недопустимо.
}
