#include <functional>
#include <iostream>
#include <string>
#include <unordered_map>

struct Room {
    int floor;
    int number;
};

// Равными считаем только ключи, у которых совпали оба поля.
struct RoomEqual {
    bool operator()(const Room& a, const Room& b) const noexcept {
        return a.floor == b.floor && a.number == b.number;
    }
};

struct RoomHash {
    std::size_t operator()(const Room& room) const noexcept {
        // Используем оба поля. Это учебное смешивание, а не гарантия
        // идеального распределения для произвольных входных данных.
        const auto a = std::hash<int>{}(room.floor);
        const auto b = std::hash<int>{}(room.number);
        return a ^ (b + std::size_t{0x9e3779b9} + (a << 6) + (a >> 2));
    }
};

int main() {
    // Шаблонные аргументы: ключ, значение, хешер, предикат равенства.
    std::unordered_map<Room, std::string, RoomHash, RoomEqual> guests;
    guests.emplace(Room{1, 12}, "Anna");
    guests.emplace(Room{2, 12}, "Boris");

    // Одинаковый номер на разных этажах — разные ключи.
    auto it = guests.find(Room{2, 12});
    if (it != guests.end()) {
        std::cout << it->second << '\n';
    }
}
