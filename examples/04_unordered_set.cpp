#include <iostream>
#include <string>
#include <unordered_set>

int main() {
    // Храним ID уже обработанных событий. Порядок не имеет значения.
    std::unordered_set<std::string> seen;
    for (const auto& id : {"A7", "B2", "A7", "C9"}) {
        // second == true только при добавлении нового ключа.
        if (seen.insert(id).second) {
            std::cout << "new: " << id << '\n';
        } else {
            std::cout << "duplicate: " << id << '\n';
        }
    }

    // find проверяет принадлежность, не изменяя таблицу.
    if (seen.find("B2") != seen.end()) {
        std::cout << "B2 already processed\n";
    }

    seen.erase("B2"); // Теперь повторное событие B2 будет считаться новым.
    std::cout << "B2 count: " << seen.count("B2") << '\n';
    std::cout << "Size: " << seen.size() << '\n';

    // Номер корзины и её размер — интерфейс наблюдения за хеш-таблицей.
    auto bucket = seen.bucket("A7");
    std::cout << "A7 bucket: " << bucket << ", size: "
              << seen.bucket_size(bucket) << '\n';
}
