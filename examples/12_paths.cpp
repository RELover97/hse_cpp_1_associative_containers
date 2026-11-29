#include <filesystem>
#include <iostream>
namespace fs = std::filesystem;
int main() {
    // Только разбираем строки пути; файлы не обязаны существовать.
    for (const fs::path p : {"src/main.cpp", "archive.tar.gz", ".gitignore", "README", "file."}) {
        std::cout << p << ": filename=" << p.filename() << " stem=" << p.stem()
                  << " extension=" << p.extension() << '\n';
    }

    // path — представление пути, создание объекта не открывает файл.
    std::cout << (fs::path{"docs"} / "notes.txt") << '\n';
}
