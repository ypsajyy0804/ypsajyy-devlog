#include <stdio.h>

int main() {
	char buf [5];
	int n = snprintf(buf, sizeof(buf), "%s", "abcdefgh");

	printf("n = %d\n", n);
	printf("buf = %s\n", buf);
	printf("cap = %zu\n", sizeof(buf));
	return 0;
}
