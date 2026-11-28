#include <stdio.h>

int main() {
    char name[10];

    printf("Enter name: ");
    if (scanf("%9s", name) == 1) {
        printf("Name: %s\n", name);
    }

    return 0;
}