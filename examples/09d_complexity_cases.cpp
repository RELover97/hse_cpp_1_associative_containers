#include <iostream>
#include <vector>

// Возвращаем число сравнений при линейном поиске, включая успешное.
// Для отсутствующего ключа приходится проверить весь массив.
std::size_t comparisons(const std::vector<int>& keys, int query) {
    std::size_t count = 0;
    for (int key : keys) {
        ++count;
        if (key == query) {
            break;
        }
    }

    return count;
}

int main() {
    for (int n : {4, 8, 16, 32}) {
        std::vector<int> keys;
        for (int i = 1; i <= n; ++i) {
            keys.push_back(i);
        }

        // Перебираем ВСЕ успешные запросы с одинаковой вероятностью 1/N.
        // Это точное математическое среднее, а не замер времени.
        std::size_t total = 0;
        std::size_t worst = 0;
        for (int query : keys) {
            const auto cost = comparisons(keys, query);
            total += cost;
            if (cost > worst) {
                worst = cost;
            }
        }

        const double average = static_cast<double>(total) / keys.size();
        const auto miss = comparisons(keys, -1);
        std::cout << "N=" << n << " best=" << comparisons(keys, 1)
                  << " average=" << average << " worst=" << worst
                  << " miss=" << miss << '\n';

        // Проверяем формулу без округления дробного среднего.
        if (2 * total != keys.size() * (keys.size() + 1)
            || worst != keys.size() || miss != keys.size()) {
            return 1;
        }
    }
}
