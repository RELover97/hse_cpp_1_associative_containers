#include <filesystem>
#include <iostream>
namespace fs = std::filesystem;
int main(int argc, char** argv) {
    const fs::path root = argc > 1 ? argv[1] : "data/demo_tree";
    try {
        // Рекурсивный обход; по умолчанию не спускается в symlink на каталог.
        for (const auto& entry : fs::recursive_directory_iterator(root)) {
            // Не считаем ссылку или папку с именем folder.txt файлом.
            if (entry.is_symlink() || !entry.is_regular_file()) {
                continue;
            }

            // extension() включает точку и учитывает регистр.
            if (entry.path().extension() == ".txt") {
                std::cout << entry.path() << '\n';
            }
        }
    } catch (const fs::filesystem_error& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
