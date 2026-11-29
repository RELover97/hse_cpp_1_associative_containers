#include <functional>
#include <iostream>
#include <set>
#include <string>

struct Student {
    std::string name;
    int points;
};

// Функтор задаёт порядок: сначала больше баллов, затем имя по алфавиту.
struct ByScore {
    bool operator()(const Student& a, const Student& b) const {
        if (a.points != b.points) {
            return a.points > b.points;
        }

        // Без второй проверки разные имена с равными баллами были бы
        // эквивалентными ключами, и set сохранил бы только одного студента.
        return a.name < b.name;
    }
};

int main() {
    // Второй аргумент шаблона set — тип компаратора.
    std::set<int, std::greater<int>> scores{82, 95, 71};
    for (int score : scores) {
        std::cout << score << ' ';
    }

    std::cout << '\n';

    // Пользовательский тип ключа и собственный компаратор.
    std::set<Student, ByScore> students{{"Anna", 82}, {"Boris", 95}, {"Daria", 95}};
    for (const auto& student : students) {
        std::cout << student.name << ": " << student.points << '\n';
    }
}
