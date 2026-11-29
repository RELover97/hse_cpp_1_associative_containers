#include <iostream>
#include <unordered_set>

void demo(bool reserve_first) {
    std::unordered_set<int> keys;

    // Порог задаём явно, чтобы видеть смысл load_factor.
    keys.max_load_factor(1.0f);
    if (reserve_first) {
        keys.reserve(1000); // Резервируем под элементы, не под байты и не под корзины.
    }

    std::cout << "reserve=" << reserve_first
              << " initial buckets=" << keys.bucket_count() << '\n';

    // До и после каждой вставки сравниваем число корзин.
    for (int i = 0; i < 1000; ++i) {
        const auto before = keys.bucket_count();
        keys.insert(i);
        if (before != keys.bucket_count()) {
            std::cout << "size=" << keys.size() << " buckets: " << before
                      << " -> " << keys.bucket_count() << '\n';
        }
    }

    std::cout << "load_factor=" << keys.load_factor() << '\n';
}

int main() {
    // Сравниваем автоматический рост с предварительной подготовкой таблицы.
    demo(false);
    demo(true);
}
