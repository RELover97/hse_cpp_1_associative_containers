#include <iostream>
#include <string>
#include <variant>

int main() {
    // Одна переменная может хранить ровно одну из перечисленных альтернатив.
    std::variant<int, std::string> value = 42;

    // Номер альтернативы задаёт порядок типов в списке шаблона:
    // 0 — int, 1 — std::string. Это не само хранимое значение.
    std::cout << "index: " << value.index() << '\n';

    // get<0> возвращает ссылку на int; обращение к неактивной
    // допустимой альтернативе бросает std::bad_variant_access.
    std::cout << std::get<0>(value) << '\n';

    // Меняем активную альтернативу, но не тип самой переменной value.
    value = std::string{"hello"};
    std::cout << "index: " << value.index() << '\n';
    std::cout << std::get<1>(value) << '\n';

    // get_if<T> безопасно проверяет активный тип.
    if (const auto* text = std::get_if<std::string>(&value)) {
        std::cout << *text << '\n'; // Указатель только при совпадении типа.
    }

    // Один вызов visit — компилятор проверяет обработчик для каждой альтернативы.
    std::visit([](const auto& x) {
        std::cout << x << '\n';
    }, value);
}
