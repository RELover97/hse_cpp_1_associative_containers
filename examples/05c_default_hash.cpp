#include <functional>
#include <iostream>
#include <string>
#include <unordered_set>
#include <type_traits>

// Упрощённая специализация std::hash<int> из libstdc++ GCC 14:
// убраны макрос и служебный базовый класс; имя наше, namespace std не меняем.
struct LibstdcxxIntHashExample {
    std::size_t operator()(int value) const noexcept {
        return static_cast<std::size_t>(value);
    }
};

int main() {
    // На libstdc++ результаты совпадают. Другие STL не обязаны делать так.
    for (int value : {10, 17, 42, -1}) {
        std::cout << "int " << value
                  << ": model=" << LibstdcxxIntHashExample{}(value)
                  << ", std=" << std::hash<int>{}(value) << '\n';
    }

    // std::hash<std::string> — стандартный тип хешера для строк.
    std::unordered_set<std::string> names{"Anna", "Boris", "Ivan"};
    using Explicit = std::unordered_set<std::string, std::hash<std::string>,
                                        std::equal_to<std::string>>;
    static_assert(std::is_same_v<decltype(names), Explicit>);

    // Получаем копию хешера, который использует наш контейнер.
    auto hash = names.hash_function();
    const std::string key = "Anna";
    const auto h = hash(key);

    // Хеш и номер корзины — не одно и то же.
    // Число корзин и конкретные хеши зависят от реализации.
    std::cout << "hash: " << h << '\n';
    std::cout << "bucket: " << names.bucket(key) << '\n';
    std::cout << "buckets: " << names.bucket_count() << '\n';
    std::cout << std::boolalpha << "same hash for same key: "
              << (h == hash(std::string{"Anna"})) << '\n';
}
