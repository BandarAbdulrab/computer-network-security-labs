#include <stdio.h>
#include <string.h>

int main()
{
    char input[100];
    size_t limit = 20;

    printf("=== INPUT VALIDATION (MAX 20 CHARS) ===\n");
    printf("Enter data: ");

    if (fgets(input, sizeof(input), stdin) == NULL)
    {
        printf("Failed to read input.\n");
        return 1;
    }

    size_t length = strcspn(input, "\n");
    if (input[length] == '\n')
    {
        input[length] = '\0';
    }
    else if (!feof(stdin))
    {
        int c;
        while ((c = getchar()) != '\n' && c != EOF)
        {
        }
    }

    if (length == 0)
    {
        printf("WARNING: Empty input rejected!\n");
    }
    else if (length > limit)
    {
        printf("WARNING: Input (%zu chars) exceeds the maximum limit of %zu chars! Data rejected.\n", length, limit);
    }
    else
    {
        printf("Data accepted (%zu chars): %s\n", length, input);
    }

    return 0;
}