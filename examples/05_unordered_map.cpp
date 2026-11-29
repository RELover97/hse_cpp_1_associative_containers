#include <iostream>
#include <string>
#include <unordered_map>

int main() {
    // Та же задача подсчёта слов, но алфавитный отчёт не требуется.
    std::unordered_map<std::string, int> counts;
    for (const auto& word : {"cat", "dog", "cat", "bird", "dog"}) {
        ++counts[word]; // Создаёт нулевой счётчик для нового слова.
    }

    // Порядок обхода не гарантирован. Значения от этого не меняются.
    for (const auto& [word, count] : counts) {
        std::cout << word << ": " << count << '\n';
    }

    // at читает существующий счётчик, а find безопасно проверяет отсутствие.
    std::cout << "cat: " << counts.at("cat") << '\n';
    if (counts.find("fox") == counts.end()) {
        std::cout << "fox not found\n";
    }

    counts.try_emplace("fox", 1);
    counts.insert_or_assign("dog", 10);
    counts.erase("bird");
    std::cout << "dog: " << counts.at("dog") << ", size: " << counts.size() << '\n';
}
