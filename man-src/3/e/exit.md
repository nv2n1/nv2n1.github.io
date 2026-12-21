---

title: "exit(3)"
name: "exit"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exit/"
description: "exit – cause normal process termination"
---

<p>exit – cause normal process termination</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
[[noreturn]] void exit(int status);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>exit</b>() function causes normal process termination and the least significant byte of <i>status</i> (i.e., <i>status &amp; 0xFF</i>) is returned to the parent (see <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2)).</p>
<p>All functions registered with <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) and <b>on_exit</b>(3) are called, in the reverse order of their registration. (It is possible for one of these functions to use <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) or <b>on_exit</b>(3) to register an additional function to be executed during exit processing; the new registration is added to the front of the list of functions that remain to be called.) If one of these functions does not return (e.g., it calls <b>_exit</b>(3), or kills itself with a signal), then none of the remaining functions is called, and further exit processing (in particular, flushing of <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3) streams) is abandoned. If a function has been registered multiple times using <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) or <b>on_exit</b>(3), then it is called as many times as it was registered.</p>
<p>All open <b><a href="/docs/linux/man/3-stdio/">stdio</a></b>(3) streams are flushed and closed. Files created by <b><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></b>(3) are removed.</p>
<p>The C standard specifies two constants, <b>EXIT_SUCCESS</b> and <b>EXIT_FAILURE</b>, that may be passed to <b>exit</b>() to indicate successful or unsuccessful termination, respectively.</p> <h2>RETURN VALUE</h2>
<p>The <b>exit</b>() function does not return.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>exit ()</td> <td>Thread safety</td> <td>MT-Unsafe race:exit</td> </tr>
</table>
<p>The <b>exit</b>() function uses a global variable that is not protected, so it is not thread-safe.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>NOTES</h2>
<p>The behavior is undefined if one of the functions registered using <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) and <b>on_exit</b>(3) calls either <b>exit</b>() or <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3). Note that a call to <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) removes registrations created using <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) and <b>on_exit</b>(3).</p>
<p>The use of <b>EXIT_SUCCESS</b> and <b>EXIT_FAILURE</b> is slightly more portable (to non-UNIX environments) than the use of 0 and some nonzero value like 1 or -1. In particular, VMS uses a different convention.</p>
<p>BSD has attempted to standardize exit codes (which some C libraries such as the GNU C library have also adopted); see the file <i>&lt;sysexits.h&gt;</i>.</p>
<p>After <b>exit</b>(), the exit status must be transmitted to the parent process. There are three cases:</p>
<dl> 
<dt>•</dt> 
<dd>If the parent has set <b>SA_NOCLDWAIT</b>, or has set the <b>SIGCHLD</b> handler to <b>SIG_IGN</b>, the status is discarded and the child dies immediately.</dd> 
<dt>•</dt> 
<dd>If the parent was waiting on the child, it is notified of the exit status and the child dies immediately.</dd> 
<dt>•</dt> 
<dd>Otherwise, the child becomes a &quot;zombie&quot; process: most of the process resources are recycled, but a slot containing minimal information about the child process (termination status, resource usage statistics) is retained in process table. This allows the parent to subsequently use <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2) (or similar) to learn the termination status of the child; at that point the zombie process slot is released.</dd>
</dl>
<p>If the implementation supports the <b>SIGCHLD</b> signal, this signal is sent to the parent. If the parent has set <b>SA_NOCLDWAIT</b>, it is undefined whether a <b>SIGCHLD</b> signal is sent.</p> <h3>Signals sent to other processes</h3>
<p>If the exiting process is a session leader and its controlling terminal is the controlling terminal of the session, then each process in the foreground process group of this controlling terminal is sent a <b>SIGHUP</b> signal, and the terminal is disassociated from this session, allowing it to be acquired by a new controlling process.</p>
<p>If the exit of the process causes a process group to become orphaned, and if any member of the newly orphaned process group is stopped, then a <b>SIGHUP</b> signal followed by a <b>SIGCONT</b> signal will be sent to each process in this process group. See <b><a href="/docs/linux/man/2-setpgid/">setpgid</a></b>(2) for an explanation of orphaned process groups.</p>
<p>Except in the above cases, where the signalled processes may be children of the terminating process, termination of a process does <i>not</i> in general cause a signal to be sent to children of that process. However, a process can use the <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) <b>PR_SET_PDEATHSIG</b> operation to arrange that it receives a signal if its parent terminates.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-get_robust_list/">get_robust_list</a></b>(2), <b><a href="/docs/linux/man/2-exit/">exit</a></b>(2), <b><a href="/docs/linux/man/2-setpgid/">setpgid</a></b>(2), <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2), <b>_exit</b>(3), <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3), <b>on_exit</b>(3), <b><a href="/docs/linux/man/3-tmpfile/">tmpfile</a></b>(3)</p>
