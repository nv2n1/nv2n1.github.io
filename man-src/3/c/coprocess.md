---
title: "coprocess(3)"
name: "coprocess"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coprocess/"
description: "coprocv, coprocvp, coprocvpe, coprocs, coprocsp – execute a command in coprocessing mode"
---

<p>coprocv, coprocvp, coprocvpe, coprocs, coprocsp – execute a command in coprocessing mode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;execs.h&gt;
pid_t coprocv(const char *path, char *const argv[], int pipefd[2]);
pid_t coprocve(const char *path, char *const argv[],
char *const envp[], int pipefd[2]);
pid_t coprocvp(const char *file, char *const argv[], int pipefd[2]);
pid_t coprocvpe(const char *file, char *const argv[],
char *const envp[], int pipefd[2]);
pid_t coprocs(const char *path, const char *command, int pipefd[2]);
pid_t coprocse(const char *path, const char *command,
char *const envp[], int pipefd[2]);
pid_t coprocsp(const char *command, int pipefd[2]);
pid_t coprocspe(const char *command, char *const envp[],
int pipefd[2]);</code></pre><p>These functions are provided by libexecs. Link with -lexecs.</p><h2>DESCRIPTION</h2>
<p>These functions run commands in coprocessing mode. They differs in the way to specify the executable file to run and its parameters. All of them define two pipes (by <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2)), create a new process by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), redirect the standard input and output of the new process in the two pipes, and exec a program by one of the <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3) functions.</p>
<p>The calling program controls both the standard input and the standard output of the called process: writing to <b>pipefd[1]</b> provides input to the coprocess while the coprocess output can be retrieved from <b>pipefd[0]</b>.</p>
<p><b>coprocv</b>, <b>coprocve</b>, <b>coprocvp</b>, <b>coprocvpe</b>, <b>coprocs</b>, <b>coprocse</b>, <b>coprocsp</b>, and <b>coprocsp</b> differ as they define the executable file to run and its arguments as <b>execv</b>, <b>execve</b>, <b>execvp</b>, <b>execvpe</b>, <b>execs</b>, <b>execse</b>, <b>execsp</b>, and <b>execsp</b>, respectively.</p>
 <h2>BUGS</h2>
<p>Bug reports should be addressed to &lt;info@virtualsquare.org&gt;</p> <h2>AUTHOR</h2>
<p>Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
