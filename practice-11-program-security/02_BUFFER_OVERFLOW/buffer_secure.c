#include <stdio.h>
#include <string.h>

int main()
{
    char input[100];
    size_t limit = 10;

    printf("=== BUFFER VALIDATION PROGRAM ===\n");
    printf("Max characters: %zu\n", limit);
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
            // Flush remaining characters from stdin
        }
    }

    if (length > limit)
    {
        printf("WARNING: Input is too long!\n");
        printf("Data rejected.\n");
    }
    else
    {
        printf("Data accepted: %s\n", input);
    }

    return 0;
}