#include <iostream>
#include <set>
#include <string>

struct Student {
    std::string name;
    int points;
};

struct ByPoints {
    bool operator()(const Student& a, const Student& b) const {
        return a.points > b.points;
    }
};

struct ByPointsAndName {
    bool operator()(const Student& a, const Student& b) const {
        if (a.points != b.points) {
            return a.points > b.points;
        }

        return a.name < b.name;
    }
};

// Намеренно некорректный для set компаратор. Проверяем только числа 1..3.
// НЕ передаём его контейнеру: он нарушает strict weak ordering.
bool bad_less(int a, int b) {
    return a + 1 < b;
}

bool equivalent(int a, int b) {
    return !bad_less(a, b) && !bad_less(b, a);
}

int main() {
    std::cout << std::boolalpha;

    // Проверяем именно отношение эквивалентности, а не operator==.
    std::cout << "1 ~ 2: " << equivalent(1, 2) << '\n';
    std::cout << "2 ~ 3: " << equivalent(2, 3) << '\n';
    std::cout << "1 ~ 3: " << equivalent(1, 3) << '\n';

    const Student anna{"Anna", 95};
    const Student boris{"Boris", 95};

    // Одинаковый балл означает один ключ по правилам ByPoints.
    std::set<Student, ByPoints> points_only;
    points_only.insert(anna);

    auto [it, inserted] = points_only.insert(boris);
    std::cout << "ByPoints: inserted=" << inserted
              << ", existing=" << it->name << '\n';

    // Дополнительное сравнение имён различает этих участников.
    std::set<Student, ByPointsAndName> full;
    full.insert(anna);
    full.insert(boris);

    std::cout << "ByPointsAndName: size=" << full.size() << '\n';
}
