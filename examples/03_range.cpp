#include <iostream>
#include <map>
#include <string>

int main() {
    // Ключ — номер заявки; значения не обязаны быть уникальными.
    std::map<int, std::string> requests{{10,"A"},{30,"B"},{20,"C"},{40,"D"}};

    // Найти все ключи в [15, 35). Две границы ищутся за O(log N).
    auto first = requests.lower_bound(15); // Первый ключ >= 15.
    auto last = requests.lower_bound(35);  // Первый ключ >= 35.
    for (auto it = first; it != last; ++it) {
        std::cout << it->first << ": " << it->second << '\n';
    }

    // Обход K результатов: O(K), всего O(log N + K).

    // upper_bound(30) возвращает первую позицию строго после 30.
    // Поэтому для закрытого диапазона [15, 30] число 30 попадёт в ответ.
    std::cout << "Closed interval [15, 30]:\n";
    auto stop = requests.upper_bound(30);
    for (auto it = first; it != stop; ++it) {
        std::cout << it->first << ": " << it->second << '\n';
    }
}
