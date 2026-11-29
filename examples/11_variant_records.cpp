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

// В каждой записи активен только один из двух типов.
using Entry = std::variant<File, Folder>;

// Два operator() — перегрузки для двух альтернатив.
struct PrintEntry {
    void operator()(const File& f) const {
        std::cout << f.name << " (" << f.bytes << " bytes)\n";
    }

    void operator()(const Folder& d) const {
        // Папку можно раскрыть: печатаем список её детей.
        std::cout << d.name << "/ (" << d.children.size() << " entries)\n";

        for (const auto& child : d.children) {
            std::cout << "  " << child << '\n';
        }
    }
};

int main() {
    const std::vector<Entry> entries{File{"notes.txt", 42}, Folder{"docs", {"guide.pdf", "readme.md"}}};

    // visit выбирает перегрузку по активному типу каждой записи.
    for (const auto& e : entries) {
        std::visit(PrintEntry{}, e);
    }
}
