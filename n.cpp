#include <iostream>
#include <vector>

int main() 
{
    std::vector<int> v = {1,2,3};
    int x = "oops"; // специально ошибка типа
    std::cout << v.size() << "\n";
v.push_back();
}

