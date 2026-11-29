#include <iostream>
#include <string>
#include <variant>
#include <vector>

struct File {
    std::string name;
    std::size_t bytes;
};

struct Folder {
    std::string name;
    std::vector<std::string> children; // Имена непосредственных детей.
};

using Entry = std::variant<File, Folder>;

struct PrintEntry {
    void operator()(const File& file) const {
        std::cout << file.name << " (" << file.bytes << " bytes)\n";
    }

    void operator()(const Folder& folder) const {
        std::cout << folder.name << "/ (" << folder.children.size() << " entries)\n";

        for (const auto& child : folder.children) {
            std::cout << "  " << child << '\n';
        }
    }
};

// Учебная модель visit только для нашего Entry и visitor с результатом void.
// Это не исходный код STL: библиотека может использовать таблицу вызовов.
void visit_model(const PrintEntry& visitor, const Entry& entry) {
    // index() — номер активного типа в списке альтернатив, начиная с нуля.
    switch (entry.index()) {
        case 0:
            // get<0> возвращает const File&: выбирается перегрузка для File.
            visitor(std::get<0>(entry));
            return;

        case 1:
            // get<1> возвращает const Folder&: выбирается другая перегрузка.
            visitor(std::get<1>(entry));
            return;

        default:
            // Редкое состояние valueless_by_exception.
            throw std::bad_variant_access{};
    }
}

int main() {
    const Entry file = File{"notes.txt", 42};
    const Entry folder = Folder{"docs", {"guide.pdf", "readme.md"}};
    const PrintEntry visitor;

    std::cout << "Manual dispatch:\n";
    visit_model(visitor, file);
    visit_model(visitor, folder);

    std::cout << "std::visit:\n";
    std::visit(visitor, file);
    std::visit(visitor, folder);
}
