#include <cstdio>
#include <iostream>
#include <map>
#include <memory>
#include <set>
#include <type_traits>
#include <utility>

// Учебный аллокатор: делегирует выделение памяти стандартному,
// но сообщает о каждом запросе. Все его экземпляры взаимозаменяемы.
template<class T>
struct LoggingAllocator {
    using value_type = T;

    LoggingAllocator() = default;

    template<class U>
    LoggingAllocator(const LoggingAllocator<U>&) noexcept {
    }

    T* allocate(std::size_t n) {
        T* p = std::allocator<T>{}.allocate(n);
        std::printf("allocate %zu element(s), %zu bytes\n", n, n * sizeof(T));
        return p;
    }

    void deallocate(T* p, std::size_t n) noexcept {
        std::printf("deallocate %zu element(s), %zu bytes\n", n, n * sizeof(T));
        std::allocator<T>{}.deallocate(p, n);
    }
};

template<class T, class U>
bool operator==(const LoggingAllocator<T>&, const LoggingAllocator<U>&) noexcept {
    return true;
}

template<class T, class U>
bool operator!=(const LoggingAllocator<T>& a, const LoggingAllocator<U>& b) noexcept {
    return !(a == b);
}

// Контейнер ровно для одного элемента. Второй параметр — тип аллокатора.
// В учебном примере поддерживаем только аллокаторы с обычным T*.
template<class T, class Alloc = std::allocator<T>>
class SimpleBox {
public:
    using allocator_type = Alloc;
    using Traits = std::allocator_traits<Alloc>;
    static_assert(std::is_same_v<typename Traits::value_type, T>);
    static_assert(std::is_same_v<typename Traits::pointer, T*>);

    explicit SimpleBox(const T& value, const Alloc& alloc = Alloc{})
        : alloc_(alloc) {
        // Шаг 1. Запрашиваем место для одного объекта.
        ptr_ = Traits::allocate(alloc_, 1);

        // Шаг 2. Создаём объект в полученной памяти.
        // Если конструктор T бросит исключение, объекта ещё нет:
        // освобождаем только сырую память и пробрасываем исключение.
        try {
            Traits::construct(alloc_, ptr_, value);
        } catch (...) {
            Traits::deallocate(alloc_, ptr_, 1);
            throw;
        }
    }

    // Запрещаем копирование владельца сырого указателя.
    SimpleBox(const SimpleBox&) = delete;
    SimpleBox& operator=(const SimpleBox&) = delete;

    ~SimpleBox() {
        // Шаг 3. Завершаем время жизни объекта.
        Traits::destroy(alloc_, ptr_);

        // Шаг 4. Возвращаем память тому же аллокатору.
        Traits::deallocate(alloc_, ptr_, 1);
    }

    const T& get() const {
        return *ptr_;
    }

private:
    Alloc alloc_;
    T* ptr_ = nullptr;
};

int main() {
    using Set = std::set<int>;
    using Map = std::map<int, int>;
    static_assert(std::is_same_v<Set::allocator_type, std::allocator<int>>);
    static_assert(std::is_same_v<Map::allocator_type,
                                 std::allocator<std::pair<const int, int>>>);

    // Один и тот же шаблон, два способа выделения памяти.
    SimpleBox<int> standard{10};
    SimpleBox<int, LoggingAllocator<int>> logging{20};

    std::cout << "standard: " << standard.get() << '\n';
    std::cout << "logging: " << logging.get() << '\n';

    // На выходе из main объекты уничтожатся автоматически.
    return (standard.get() == 10 && logging.get() == 20) ? 0 : 1;
}
