#include <iostream>
#include <set>

// Учебный узел обычного BST. Это не внутренний тип std::set.
struct Node {
    int key;
    const Node* left = nullptr;
    const Node* right = nullptr;
};

void inorder(const Node* node) {
    // Пустое поддерево: больше нечего обходить.
    if (node == nullptr) {
        return;
    }

    // Левое поддерево, сам узел, правое поддерево.
    inorder(node->left);
    std::cout << node->key << ' ';
    inorder(node->right);
}

void preorder(const Node* node) {
    if (node == nullptr) {
        return;
    }

    // Сначала посещаем родителя, затем его потомков.
    std::cout << node->key << ' ';
    preorder(node->left);
    preorder(node->right);
}

void postorder(const Node* node) {
    if (node == nullptr) {
        return;
    }

    // Сначала оба поддерева, затем родитель.
    postorder(node->left);
    postorder(node->right);
    std::cout << node->key << ' ';
}

int main() {
    // Строим фиксированное дерево с ключами 1..7 снизу вверх.
    // Все узлы живут до конца main; динамическая память не нужна.
    const Node n1{1}, n3{3}, n5{5}, n7{7};
    const Node n2{2, &n1, &n3};
    const Node n6{6, &n5, &n7};
    const Node root{4, &n2, &n6};

    std::cout << "in-order:   ";
    inorder(&root);
    std::cout << '\n';

    std::cout << "pre-order:  ";
    preorder(&root);
    std::cout << '\n';

    std::cout << "post-order: ";
    postorder(&root);
    std::cout << '\n';

    // STL предоставляет упорядоченный обход, но не доступ к узлам дерева.
    const std::set<int> keys{4, 2, 6, 1, 3, 5, 7};

    std::cout << "set:        ";
    for (int key : keys) {
        std::cout << key << ' ';
    }

    std::cout << '\n';
}
