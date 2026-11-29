#include <cmath>
#include <iostream>
#include <unordered_set>

void show(const char* stage, const std::unordered_set<int>& keys) {
    std::cout << stage << ": N=" << keys.size()
              << ", B=" << keys.bucket_count()
              << ", load=" << keys.load_factor()
              << ", max_load=" << keys.max_load_factor() << '\n';
}

int main() {
    std::unordered_set<int> keys;

    // Выбираем порог заранее. STL сама выбирает фактическое число корзин.
    keys.max_load_factor(0.75f);
    keys.rehash(4);
    show("empty", keys);

    // Заполняем до максимально допустимого целого N без роста.
    const auto old_buckets = keys.bucket_count();
    const auto limit = static_cast<std::size_t>(
        std::floor(old_buckets * keys.max_load_factor()));

    for (std::size_t i = 0; i < limit; ++i) {
        keys.insert(static_cast<int>(i));
    }
    show("before insert", keys);

    // Что будет с нагрузкой, если оставить старое число корзин?
    std::cout << "predicted load: "
              << static_cast<double>(keys.size() + 1) / keys.bucket_count()
              << '\n';

    // Новый уникальный ключ пересекает порог; таблица растёт сама.
    const auto before = keys.bucket_count();
    keys.insert(static_cast<int>(limit));
    show("after insert", keys);

    // Проверяем реальный рост и соблюдение порога, не фиксируя размер STL.
    if (keys.bucket_count() <= before ||
        keys.load_factor() > keys.max_load_factor()) {
        return 1;
    }

    return 0;
}
