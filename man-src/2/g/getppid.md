---

title: "getppid(2)"
name: "getppid"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getppid/"
description: "getpid, getppid – get process identification"
---

<p>getpid, getppid – get process identification</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
pid_t getpid(void);
pid_t getppid(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>getpid</b>() returns the process ID (PID) of the calling process. (This is often used by routines that generate unique temporary filenames.)</p>
<p><b>getppid</b>() returns the process ID of the parent of the calling process. This will be either the ID of the process that created this process using <b>fork</b>(), or, if that process has already terminated, the ID of the process to which this process has been reparented (either <b><a href="/docs/linux/man/1-init/">init</a></b>(1) or a &quot;subreaper&quot; process defined via the <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) <b>PR_SET_CHILD_SUBREAPER</b> operation).</p> <h2>ERRORS</h2>
<p>These functions are always successful.</p> <h2>VERSIONS</h2>
<p>On Alpha, instead of a pair of <b>getpid</b>() and <b>getppid</b>() system calls, a single <b>getxpid</b>() system call is provided, which returns a pair of PID and parent PID. The glibc <b>getpid</b>() and <b>getppid</b>() wrapper functions transparently deal with this. See <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2) for details regarding register mapping.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>4.3BSD, SVr4, POSIX.1-1988.</p> <h3>C library/kernel differences</h3>
<p>From glibc 2.3.4 up to and including glibc 2.24, the glibc wrapper function for <b>getpid</b>() cached PIDs, with the goal of avoiding additional system calls when a process calls <b>getpid</b>() repeatedly. Normally this caching was invisible, but its correct operation relied on support in the wrapper functions for <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-vfork/">vfork</a></b>(2), and <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2): if an application bypassed the glibc wrappers for these system calls by using <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2), then a call to <b>getpid</b>() in the child would return the wrong value (to be precise: it would return the PID of the parent process). In addition, there were cases where <b>getpid</b>() could return the wrong value even when invoking <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) via the glibc wrapper function. (For a discussion of one such case, see BUGS in <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).) Furthermore, the complexity of the caching code had been the source of a few bugs within glibc over the years.</p>
<p>Because of the aforementioned problems, since glibc 2.25, the PID cache is removed: calls to <b>getpid</b>() always invoke the actual system call, rather than returning a cached value.</p> <h2>NOTES</h2>
<p>If the caller's parent is in a different PID namespace (see <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7)), <b>getppid</b>() returns 0.</p>
<p>From a kernel perspective, the PID (which is shared by all of the threads in a multithreaded process) is sometimes also known as the thread group ID (TGID). This contrasts with the kernel thread ID (TID), which is unique for each thread. For further details, see <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2) and the discussion of the <b>CLONE_THREAD</b> flag in <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3), <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3), <b><a href="/docs/linux/man/3-tempnam/">tempnam</a></b>(3), <b><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></b>(3), <b><a href="/docs/linux/man/3-tmpnam/">tmpnam</a></b>(3), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7)</p>
