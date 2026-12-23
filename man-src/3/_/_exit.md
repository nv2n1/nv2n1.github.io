---
title: "_Exit(3)"
name: "_exit"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_exit/"
description: "_exit, _Exit – terminate the calling process"
---

<p>_exit, _Exit – terminate the calling process</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
[[noreturn]] void _exit(int status);
#include &lt;stdlib.h&gt;
[[noreturn]] void _Exit(int status);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>_Exit():</p><pre><code>    _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p><b>_exit</b>() terminates the calling process &quot;immediately&quot;. Any open file descriptors belonging to the process are closed. Any children of the process are inherited by <b><a href="/docs/linux/man/1-init/">init</a></b>(1) (or by the nearest &quot;subreaper&quot; process as defined through the use of the <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) <b>PR_SET_CHILD_SUBREAPER</b> operation). The process's parent is sent a <b>SIGCHLD</b> signal.</p>
<p>The value <i>status &amp; 0xFF</i> is returned to the parent process as the process's exit status, and can be collected by the parent using one of the <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2) family of calls.</p>
<p>The function <b>_Exit</b>() is equivalent to <b>_exit</b>().</p> <h2>RETURN VALUE</h2>
<p>These functions do not return.</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>_exit</b>()</dt> 
<dd>POSIX.1-2024.</dd> 
<dt><b>_Exit</b>()</dt> 
<dd>C11, POSIX.1-2024.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>_exit</b>()</dt> 
<dd>4.3BSD, SVr4, POSIX.1-1988.</dd> 
<dt><b>_Exit</b>()</dt> 
<dd>C99, POSIX.1-2001.</dd>
</dl>
<p>Up to glibc 2.3, these functions invoked <b><a href="/docs/linux/man/2-exit/">exit</a></b>(2). Since glibc 2.3, they invoke <b><a href="/docs/linux/man/2-exit_group/">exit_group</a></b>(2), in order to terminate all of the threads in a process.</p> <h2>NOTES</h2>
<p>For a discussion on the effects of an exit, the transmission of exit status, zombie processes, signals sent, and so on, see <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3).</p>
<p>The function <b>_exit</b>() is like <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), but does not call any functions registered with <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) or <b><a href="/docs/linux/man/3-on_exit/">on_exit</a></b>(3). Open <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3) streams are not flushed. On the other hand, <b>_exit</b>() does close open file descriptors, and this may cause an unknown delay, waiting for pending output to finish. If the delay is undesired, it may be useful to call functions like <b><a href="/docs/linux/man/3-tcflush/">tcflush</a></b>(3) before calling <b>_exit</b>(). Whether any pending I/O is canceled, and which pending I/O may be canceled upon <b>_exit</b>(), is implementation-dependent.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-exit/">exit</a></b>(2), <b><a href="/docs/linux/man/2-exit_group/">exit_group</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2), <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2), <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2), <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3), <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), <b><a href="/docs/linux/man/3-on_exit/">on_exit</a></b>(3), <b>termios</b>(7)</p>
