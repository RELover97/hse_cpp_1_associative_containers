#include <filesystem>
#include <iostream>
#include <system_error>
namespace fs = std::filesystem;
int main(int argc, char** argv) {
    const fs::path root = argc > 1 ? argv[1] : "data/demo_tree";
    std::error_code ec;
    fs::recursive_directory_iterator it(root, ec), end;

    // Конструктор с error_code сообщает ошибку через ec.
    if (ec) {
        std::cerr << "open: " << ec.message() << '\n';
        return 1;
    }

    while (it != end) {
        // Сохраняем путь до продвижения итератора.
        const auto path = it->path();
        const auto status = it->symlink_status(ec);
        if (ec) {
            std::cerr << path << ": " << ec.message() << '\n';
            ec.clear(); // Ошибка конкретной записи: пробуем продолжить.
        } else if (fs::is_regular_file(status)) {
            std::cout << path << '\n';
        }

        it.increment(ec); // Операция продвижения тоже может завершиться ошибкой.
        if (ec) {
            // При ошибке продвижения не обещаем полный результат.
            std::cerr << "walk interrupted: " << ec.message() << '\n';
            return 1;
        }
    }
}
