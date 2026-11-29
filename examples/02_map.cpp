#include <iostream>
#include <map>
#include <string>
#include <vector>

int main() {
    // Ключ — слово, значение — количество его появлений.
    const std::vector<std::string> words{"cat", "dog", "cat", "bird", "dog"};
    std::map<std::string, int> counts;
    for (const auto& word : words) {
        // Если ключа нет, [] вставляет пару со значением int{} (0).
        // Затем увеличиваем значение по ссылке, возвращённой [] .
        ++counts[word];
    }

    for (const auto& [word, count] : counts) {
        std::cout << word << ": " << count << '\n';
    }

    // find и at не создают отсутствующих элементов.
    auto it = counts.find("cat");
    if (it != counts.end()) {
        std::cout << "cat: " << it->second << '\n';
    }

    std::cout << "dog: " << counts.at("dog") << '\n';

    // insert НЕ заменяет значение по существующему ключу.
    auto result = counts.insert({"cat", 99});
    std::cout << "insert cat: " << result.second << '\n';
    std::cout << "cat still: " << counts.at("cat") << '\n';

    // insert_or_assign, напротив, обновляет существующее значение.
    counts.insert_or_assign("cat", 7);

    // try_emplace создаёт значение только при отсутствии ключа.
    counts.try_emplace("fox", 1);
    counts.try_emplace("fox", 99); // fox останется равным 1.
    counts.erase("bird");
    std::cout << "cat=" << counts.at("cat") << ", fox=" << counts.at("fox")
              << ", size=" << counts.size() << '\n';
}
