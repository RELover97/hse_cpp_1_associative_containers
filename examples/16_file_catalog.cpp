#include <cstdint>
#include <filesystem>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <variant>
#include <utility>
#include <vector>

namespace fs = std::filesystem;

struct File {
    fs::path path;
    std::uintmax_t bytes;
};

struct Directory {
    fs::path path;
    std::vector<fs::path> children; // Имена всех непосредственных записей.
};

using Entry = std::variant<File, Directory>;

struct Stats {
    std::size_t count = 0;
    std::uintmax_t bytes = 0;
};

struct PrintEntry {
    void operator()(const File& f) const {
        std::cout << f.path << " (" << f.bytes << " B)\n";
    }

    void operator()(const Directory& d) const {
        // Раскрываем папку: выводим имена её непосредственных детей.
        std::cout << d.path << " [dir, " << d.children.size() << " entries]\n";

        for (const auto& child : d.children) {
            std::cout << "  child: " << child << '\n';
        }
    }
};

int main(int argc, char** argv) {
    const fs::path root = argc > 1 ? argv[1] : "data/demo_tree";
    const std::string query = argc > 2 ? argv[2] : "notes.txt";

    // Основное хранилище. Позиции элементов начинаются с нуля.
    std::vector<Entry> entries;
    std::map<std::string, Stats> stats; // Упорядоченный отчёт по расширениям.
    std::set<std::string> extensions; // Уникальные расширения, в порядке ключей.
    std::unordered_map<std::string, std::vector<std::size_t>> by_name; // Поисковый индекс: имя → позиции в entries.
    std::unordered_set<std::string> repeated_names; // Имена, встречавшиеся >1 раза.
    try {
        for (const auto& entry : fs::recursive_directory_iterator(root)) {
            const auto status = entry.symlink_status(); // Не следуем за ссылками.
            const auto relative = entry.path().lexically_relative(root);

            if (fs::is_directory(status)) {
                // Получаем содержимое именно этого уровня, без рекурсии.
                Directory directory{relative, {}};

                for (const auto& child : fs::directory_iterator(entry.path())) {
                    directory.children.push_back(child.path().filename());
                }

                entries.emplace_back(std::move(directory));
            } else if (fs::is_regular_file(status)) {
                const auto bytes = entry.file_size();
                const auto name = relative.filename().string();
                const auto ext = relative.extension().string(); // Регистр сохраняем.

                // Номер будущего элемента, не адрес в памяти.
                const auto position = entries.size();
                entries.emplace_back(File{relative, bytes});

                // [] создаст нулевую статистику для нового расширения.
                auto& group = stats[ext];
                ++group.count;
                group.bytes += bytes;
                extensions.insert(ext);

                // В разных каталогах могут лежать файлы с одним именем.
                auto& matches = by_name[name];
                if (!matches.empty()) {
                    repeated_names.insert(name);
                }

                matches.push_back(position);
            }
        }
    } catch (const fs::filesystem_error& e) {
        // Не выдаём неполный результат за полный каталог.
        std::cerr << "scan failed: " << e.what() << '\n';
        return 1;
    }

    std::cout << "Extensions: " << extensions.size() << '\n';
    for (const auto& ext : extensions) {
        const auto& s = stats.at(ext);
        std::cout << (ext.empty() ? "[none]" : ext) << ": " << s.count << " files, " << s.bytes << " B\n";
    }

    // Запрос не должен менять индекс: find вместо [].
    std::cout << "Search: " << query << '\n';
    if (auto it = by_name.find(query); it != by_name.end()) {
        for (auto position : it->second) {
            std::visit(PrintEntry{}, entries[position]);
        }
    } else {
        std::cout << "not found\n";
    }

    std::cout << "Repeated names: " << repeated_names.size() << '\n';
    for (const auto& name : repeated_names) {
        std::cout << "Repeated: " << name << '\n';
    }

    // Показать обработку обеих альтернатив, без предположений о порядке обхода.
    std::cout << "All entries:\n";
    for (const auto& entry : entries) {
        std::visit(PrintEntry{}, entry);
    }
}
