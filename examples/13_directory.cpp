#include <filesystem>
#include <iostream>
namespace fs = std::filesystem;
int main(int argc, char** argv) {
    const fs::path root = argc > 1 ? argv[1] : "data/demo_tree";
    try {
        // Только непосредственные дети; порядок не обещан.
        for (const auto& entry : fs::directory_iterator(root)) {
            std::cout << entry.path().filename() << '\n';
        }
    } catch (const fs::filesystem_error& e) {
        // Например, каталог отсутствует или нет прав на чтение.
        std::cerr << e.what() << '\n';
        return 1;
    }
}
