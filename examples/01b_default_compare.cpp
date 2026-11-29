#include <functional>
#include <iostream>
#include <set>
#include <type_traits>

int main() {
    // Если Compare не указан, контейнер использует std::less<int>.
    std::set<int> implicit{30, 10, 20};
    std::set<int, std::less<int>> explicit_less{30, 10, 20};
    static_assert(std::is_same_v<decltype(implicit), decltype(explicit_less)>);

    // Компаратор — обычный вызываемый объект.
    auto before = implicit.key_comp();
    std::cout << std::boolalpha << before(10, 20) << '\n'; // true
    std::cout << before(20, 10) << '\n';                   // false

    // Меняем тип компаратора, а не алгоритм обхода.
    std::set<int, std::greater<int>> descending{30, 10, 20};
    for (int key : implicit) {
        std::cout << key << ' ';
    }

    std::cout << '\n';
    for (int key : descending) {
        std::cout << key << ' ';
    }

    std::cout << '\n';
}
