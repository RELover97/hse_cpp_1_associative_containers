#include <iostream>
#include <set>
#include <string>

int main() {
    // Список гостей: имя — ключ, дополнительных данных нет.
    // set сам поддерживает уникальность и порядок ключей.
    std::set<std::string> names{"Ivan", "Anna", "Boris"};
    std::cout << std::boolalpha;

    // insert возвращает std::pair<iterator, bool>.
    // auto выводит тип пары; [it, inserted] именует её компоненты.
    auto [it, inserted] = names.insert("Anna");
    std::cout << *it << ": inserted=" << inserted << '\n';

    names.insert("Daria"); // Новый ключ появится в нужном месте.

    // find возвращает end(), если ключ не найден. end() не разыменовываем.
    auto boris = names.find("Boris");
    if (boris != names.end()) {
        std::cout << "Found: " << *boris << '\n';
    }

    std::cout << "Olga count: " << names.count("Olga") << '\n'; // 0 или 1.

    // erase(key) возвращает количество удалённых ключей.
    std::cout << "Removed Ivan: " << names.erase("Ivan") << '\n';
    std::cout << "Size: " << names.size() << '\n';

    // Обход от begin() до end() происходит по алфавиту.
    for (const auto& name : names) {
        std::cout << name << '\n';
    }

    names.clear();
    std::cout << "Empty: " << names.empty() << '\n';
}
