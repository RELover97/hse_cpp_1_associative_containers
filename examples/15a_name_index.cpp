#include <filesystem>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>

namespace fs = std::filesystem;

int main() {
    // Упрощённая модель каталога: пока храним только пути файлов.
    const std::vector<fs::path> entries{
        "docs/notes.txt",
        "src/main.cpp",
        "notes.txt"
    };

    const std::string query = "notes.txt";

    // Без индекса каждый запрос заново проверяет все имена.
    std::cout << "Linear search:\n";
    std::size_t checked = 0;

    for (const auto& path : entries) {
        ++checked;

        if (path.filename() == query) {
            std::cout << path << '\n';
        }
    }

    std::cout << "Checked paths: " << checked << '\n';

    // Индекс — дополнительный словарь, не копия основного хранилища.
    // Ключ — имя файла. Значение — все его позиции в entries.
    std::unordered_map<std::string, std::vector<std::size_t>> by_name;

    for (std::size_t position = 0; position < entries.size(); ++position) {
        const auto name = entries[position].filename().string();

        by_name[name].push_back(position);
    }

    // Теперь можно многократно искать по имени без полного перебора.
    std::cout << "Indexed search:\n";

    if (const auto it = by_name.find(query); it != by_name.end()) {
        for (const auto position : it->second) {
            std::cout << "position " << position << ": "
                      << entries[position] << '\n';
        }
    }

    // find не создаёт пустую запись при отсутствии имени.
    std::cout << "missing.txt: "
              << (by_name.find("missing.txt") == by_name.end()
                      ? "not found" : "found") << '\n';
}
