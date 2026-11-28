#include <stdio.h>
#include <string.h>

int main()
{
    char name[10];

    printf("=== BUFFER SIMULATION ===\n");
    printf("Buffer capacity: 10 bytes\n");
    printf("Max characters : 9\n");
    printf("Enter name: ");

    fgets(name, sizeof(name), stdin);

    printf("\nStored data: %s\n", name);
    printf("Data length: %lu characters\n", (unsigned long)strlen(name));

    return 0;
}