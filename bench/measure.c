// Runs a command with its output thrown away and prints "seconds peak_kb". Linux counts the
// launcher's own memory towards a child's peak, so the launcher has to be tiny.
#include <fcntl.h>
#include <stdio.h>
#include <sys/resource.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

int main(int argc, char **argv) {
    struct timespec a, b;
    clock_gettime(CLOCK_MONOTONIC, &a);
    pid_t p = vfork();
    if (p == 0) {
        dup2(open("/dev/null", O_WRONLY), 1);
        execvp(argv[1], argv + 1);
        _exit(127);
    }
    int status;
    struct rusage use;
    wait4(p, &status, 0, &use);
    clock_gettime(CLOCK_MONOTONIC, &b);
    printf("%.6f %ld\n", (b.tv_sec - a.tv_sec) + (b.tv_nsec - a.tv_nsec) / 1e9, use.ru_maxrss);
    return status != 0;
}
