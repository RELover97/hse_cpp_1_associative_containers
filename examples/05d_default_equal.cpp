#include <functional>
#include <iostream>
#include <string>
#include <unordered_set>

int main() {
    std::unordered_set<std::string> names{"Anna"};

    // Стандартное равенство для строк вызывает operator==.
    auto equal = names.key_eq();
    std::cout << std::boolalpha;
    std::cout << equal("Anna", "Anna") << '\n'; // true
    std::cout << equal("Anna", "anna") << '\n'; // false

    // Равные ключи обязаны иметь одинаковый хеш.
    // Неравные ключи могут иметь совпадающие хеши.
    auto [pos, inserted] = names.insert("Anna");
    std::cout << *pos << ": inserted=" << inserted << '\n';
    names.insert("anna");
    std::cout << "size: " << names.size() << '\n'; // 2
}
