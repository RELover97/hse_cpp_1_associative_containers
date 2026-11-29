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

// Вариант без variant: все поля существуют одновременно,
// а программист обязан следить за их согласованностью с флагом.
struct TaggedEntry {
    bool is_folder;
    std::string name;
    std::size_t bytes;
    std::vector<std::string> children;
};

using Entry = std::variant<File, Folder>;

int main() {
    // Запись — строка будущего отчёта, а не открытый файл.
    // Нужно хранить файлы и папки в одном списке в порядке добавления.
    std::vector<TaggedEntry> old_entries{
        {false, "empty.txt", 0, {}},
        {true, "docs", 0, {"guide.pdf", "readme.md"}}
    };

    // Тип TaggedEntry разрешает противоречивое состояние.
    old_entries[0].children.push_back("guide.pdf");
    std::cout << "Tagged regular file has children: "
              << old_entries[0].children.size() << '\n';

    // Вместо одного набора полей используем две осмысленные структуры.
    // Обычный File не имеет списка детей. У Folder он есть.
    // Пустая папка и пустой файл — оба корректны, но это разные типы.
    const std::vector<Entry> entries{
        File{"empty.txt", 0},
        Folder{"docs", {"guide.pdf", "readme.md"}},
        File{"notes.txt", 42}
    };

    for (const auto& entry : entries) {
        // get_if возвращает указатель только при совпадении активного типа.
        if (const auto* file = std::get_if<File>(&entry)) {
            std::cout << file->name << " (" << file->bytes << " bytes)\n";
        } else if (const auto* folder = std::get_if<Folder>(&entry)) {
            std::cout << folder->name << "/ (" << folder->children.size() << " entries)\n";

            for (const auto& child : folder->children) {
                std::cout << "  " << child << '\n';
            }
        }
    }
}
