---

title: "waitpid(2)"
name: "waitpid"
section: "2"
letter: "w"
url: "/docs/linux/man/2-waitpid/"
description: "wait, waitpid, waitid – wait for process to change state"
---

<p>wait, waitpid, waitid – wait for process to change state</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/wait.h&gt;
pid_t wait(int *_Nullable wstatus);
pid_t waitpid(pid_t pid, int *_Nullable wstatus, int options);
int waitid(idtype_t idtype, id_t id, siginfo_t *infop, int options);
                /* This is the glibc and POSIX interface; see
                   VERSIONS for information on the raw system call.  */</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>waitid():</p><pre><code>    Since glibc 2.26:
        _XOPEN_SOURCE &gt;= 500 || _POSIX_C_SOURCE &gt;= 200809L
    glibc 2.25 and earlier:
        _XOPEN_SOURCE
            || /* Since glibc 2.12: */ _POSIX_C_SOURCE &gt;= 200809L
            || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>All of these system calls are used to wait for state changes in a child of the calling process, and obtain information about the child whose state has changed. A state change is considered to be: the child terminated; the child was stopped by a signal; or the child was resumed by a signal. In the case of a terminated child, performing a wait allows the system to release the resources associated with the child; if a wait is not performed, then the terminated child remains in a &quot;zombie&quot; state (see NOTES below).</p>
<p>If a child has already changed state, then these calls return immediately. Otherwise, they block until either a child changes state or a signal handler interrupts the call (assuming that system calls are not automatically restarted using the <b>SA_RESTART</b> flag of <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2)). In the remainder of this page, a child whose state has changed and which has not yet been waited upon by one of these system calls is termed <i>waitable</i>.</p> <h3>wait() and waitpid()</h3>
<p>The <b>wait</b>() system call suspends execution of the calling thread until one of its children terminates. The call <i>wait(&amp;wstatus)</i> is equivalent to:</p>

<pre>waitpid(-1, &amp;wstatus, 0);
</pre><p>The <b>waitpid</b>() system call suspends execution of the calling thread until a child specified by <i>pid</i> argument has changed state. By default, <b>waitpid</b>() waits only for terminated children, but this behavior is modifiable via the <i>options</i> argument, as described below.</p>
<p>The value of <i>pid</i> can be:</p>
<dl> 
<dt>&lt; <b>-1</b></dt> 
<dd>meaning wait for any child process whose process group ID is equal to the absolute value of <i>pid</i>.</dd> 
<dt><b>-1</b></dt> 
<dd>meaning wait for any child process.</dd> 
<dt><b>0</b></dt> 
<dd>meaning wait for any child process whose process group ID is equal to that of the calling process at the time of the call to <b>waitpid</b>().</dd> 
<dt>&gt; <b>0</b></dt> 
<dd>meaning wait for the child whose process ID is equal to the value of <i>pid</i>.</dd>
</dl>
<p>The value of <i>options</i> is an OR of zero or more of the following constants:</p>
<dl> 
<dt><b>WNOHANG</b></dt> 
<dd>return immediately if no child has exited.</dd> 
<dt><b>WUNTRACED</b></dt> 
<dd>also return if a child has stopped (but not traced via <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2)). Status for <i>traced</i> children which have stopped is provided even if this option is not specified.</dd> 
<dt><b>WCONTINUED</b> (since Linux 2.6.10)</dt> 
<dd>also return if a stopped child has been resumed by delivery of <b>SIGCONT</b>.</dd>
</dl>
<p>(For Linux-only options, see below.)</p>
<p>If <i>wstatus</i> is not NULL, <b>wait</b>() and <b>waitpid</b>() store status information in the <i>int</i> to which it points. This integer can be inspected with the following macros (which take the integer itself as an argument, not a pointer to it, as is done in <b>wait</b>() and <b>waitpid</b>()!):</p>
<dl> 
<dt><b>WIFEXITED(</b><i>wstatus</i><b>)</b></dt> 
<dd>returns true if the child terminated normally, that is, by calling <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) or <b>_exit</b>(3), or by returning from main().</dd> 
<dt><b>WEXITSTATUS(</b><i>wstatus</i><b>)</b></dt> 
<dd>returns the exit status of the child. This consists of the least significant 8 bits of the <i>status</i> argument that the child specified in a call to <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) or <b>_exit</b>(3) or as the argument for a return statement in main(). This macro should be employed only if <b>WIFEXITED</b> returned true.</dd> 
<dt><b>WIFSIGNALED(</b><i>wstatus</i><b>)</b></dt> 
<dd>returns true if the child process was terminated by a signal.</dd> 
<dt><b>WTERMSIG(</b><i>wstatus</i><b>)</b></dt> 
<dd>returns the number of the signal that caused the child process to terminate. This macro should be employed only if <b>WIFSIGNALED</b> returned true.</dd> 
<dt><b>WCOREDUMP(</b><i>wstatus</i><b>)</b><i> // POSIX.1-2024</i></dt> 
<dd>returns true if the child produced a core dump (see <b><a href="/docs/linux/man/5-core/">core</a></b>(5)). This macro should be employed only if <b>WIFSIGNALED</b> returned true.</dd> 
<dt><b>WIFSTOPPED(</b><i>wstatus</i><b>)</b><i> // POSIX.1-2024</i></dt> 
<dd>returns true if the child process was stopped by delivery of a signal; this is possible only if the call was done using <b>WUNTRACED</b> or when the child is being traced (see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2)).</dd> 
<dt><b>WSTOPSIG(</b><i>wstatus</i><b>)</b></dt> 
<dd>returns the number of the signal which caused the child to stop. This macro should be employed only if <b>WIFSTOPPED</b> returned true.</dd> 
<dt><b>WIFCONTINUED(</b><i>wstatus</i><b>)</b></dt> 
<dd>(since Linux 2.6.10) returns true if the child process was resumed by delivery of <b>SIGCONT</b>.</dd>
</dl> <h3>waitid()</h3>
<p>The <b>waitid</b>() system call (available since Linux 2.6.9) provides more precise control over which child state changes to wait for.</p>
<p>The <i>idtype</i> and <i>id</i> arguments select the child(ren) to wait for, as follows:</p>
<dl> 
<dt><i>idtype</i> == <i><b>P_PID</b></i></dt> 
<dd>Wait for the child whose process ID matches <i>id</i>.</dd> 
<dt><i>idtype</i> == <i><b>P_PIDFD</b></i> (since Linux 5.4)</dt> 
<dd>Wait for the child referred to by the PID file descriptor specified in <i>id</i>. (See <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2) for further information on PID file descriptors.)</dd> 
<dt><i>idtype</i> == <i><b>P_PGID</b></i></dt> 
<dd>Wait for any child whose process group ID matches <i>id</i>. Since Linux 5.4, if <i>id</i> is zero, then wait for any child that is in the same process group as the caller's process group at the time of the call.</dd> 
<dt><i>idtype</i> == <i><b>P_ALL</b></i></dt> 
<dd>Wait for any child; <i>id</i> is ignored.</dd>
</dl>
<p>The child state changes to wait for are specified by ORing one or more of the following flags in <i>options</i>:</p>
<dl> 
<dt><b>WEXITED</b></dt> 
<dd>Wait for children that have terminated.</dd> 
<dt><b>WSTOPPED</b></dt> 
<dd>Wait for children that have been stopped by delivery of a signal.</dd> 
<dt><b>WCONTINUED</b></dt> 
<dd>Wait for (previously stopped) children that have been resumed by delivery of <b>SIGCONT</b>.</dd>
</dl>
<p>The following flags may additionally be ORed in <i>options</i>:</p>
<dl> 
<dt><b>WNOHANG</b></dt> 
<dd>As for <b>waitpid</b>().</dd> 
<dt><b>WNOWAIT</b></dt> 
<dd>Leave the child in a waitable state; a later wait call can be used to again retrieve the child status information.</dd>
</dl>
<p>Upon successful return, <b>waitid</b>() fills in the following fields of the <i>siginfo_t</i> structure pointed to by <i>infop</i>:</p>
<dl> 
<dt><i>si_pid</i></dt> 
<dd>The process ID of the child.</dd> 
<dt><i>si_uid</i></dt> 
<dd>The real user ID of the child. (This field is not set on most other implementations.)</dd> 
<dt><i>si_signo</i></dt> 
<dd>Always set to <b>SIGCHLD</b>.</dd> 
<dt><i>si_status</i></dt> 
<dd>Either the exit status of the child, as given to <b>_exit</b>(3) (or <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3)), or the signal that caused the child to terminate, stop, or continue. The <i>si_code</i> field can be used to determine how to interpret this field.</dd> 
<dt><i>si_code</i></dt> 
<dd>Set to one of: <b>CLD_EXITED</b> (child called <b>_exit</b>(3)); <b>CLD_KILLED</b> (child killed by signal); <b>CLD_DUMPED</b> (child killed by signal, and dumped core); <b>CLD_STOPPED</b> (child stopped by signal); <b>CLD_TRAPPED</b> (traced child has trapped); or <b>CLD_CONTINUED</b> (child continued by <b>SIGCONT</b>).</dd>
</dl>
<p>If <b>WNOHANG</b> was specified in <i>options</i> and there were no children in a waitable state, then <b>waitid</b>() returns 0 immediately and the state of the <i>siginfo_t</i> structure pointed to by <i>infop</i> depends on the implementation. To (portably) distinguish this case from that where a child was in a waitable state, zero out the <i>si_pid</i> field before the call and check for a nonzero value in this field after the call returns.</p>
<p>POSIX.1-2008 Technical Corrigendum 1 (2013) adds the requirement that when <b>WNOHANG</b> is specified in <i>options</i> and there were no children in a waitable state, then <b>waitid</b>() should zero out the <i>si_pid</i> and <i>si_signo</i> fields of the structure. On Linux and other implementations that adhere to this requirement, it is not necessary to zero out the <i>si_pid</i> field before calling <b>waitid</b>(). However, not all implementations follow the POSIX.1 specification on this point.</p> <h2>RETURN VALUE</h2>
<p><b>wait</b>(): on success, returns the process ID of the terminated child; on failure, -1 is returned.</p>
<p><b>waitpid</b>(): on success, returns the process ID of the child whose state has changed; if <b>WNOHANG</b> was specified and one or more child(ren) specified by <i>pid</i> exist, but have not yet changed state, then 0 is returned. On failure, -1 is returned.</p>
<p><b>waitid</b>(): returns 0 on success or if <b>WNOHANG</b> was specified and no child(ren) specified by <i>id</i> has yet changed state; on failure, -1 is returned.</p>
<p>On failure, each of these calls sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The PID file descriptor specified in <i>id</i> is nonblocking and the process that it refers to has not terminated.</dd> 
<dt><b>ECHILD</b></dt> 
<dd>(for <b>wait</b>()) The calling process does not have any unwaited-for children.</dd> 
<dt><b>ECHILD</b></dt> 
<dd>(for <b>waitpid</b>() or <b>waitid</b>()) The process specified by <i>pid</i> (<b>waitpid</b>()) or <i>idtype</i> and <i>id</i> (<b>waitid</b>()) does not exist or is not a child of the calling process. (This can happen for one's own child if the action for <b>SIGCHLD</b> is set to <b>SIG_IGN</b>. See also the <i>Linux Notes</i> section about threads.)</dd> 
<dt><b>EINTR</b></dt> 
<dd><b>WNOHANG</b> was not set and an unblocked signal or a <b>SIGCHLD</b> was caught; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>options</i> argument was invalid.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>(for <b>wait</b>() or <b>waitpid</b>()) <i>pid</i> is equal to <b>INT_MIN</b>.</dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p><b>wait</b>() is actually a library function that (in glibc) is implemented as a call to <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2).</p>
<p>On some architectures, there is no <b>waitpid</b>() system call; instead, this interface is implemented via a C library wrapper function that calls <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2).</p>
<p>The raw <b>waitid</b>() system call takes a fifth argument, of type <i>struct rusage *</i>. If this argument is non-NULL, then it is used to return resource usage information about the child, in the same manner as <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2). See <b><a href="/docs/linux/man/2-getrusage/">getrusage</a></b>(2) for details.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>SVr4, 4.3BSD, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>A child that terminates, but has not been waited for becomes a &quot;zombie&quot;. The kernel maintains a minimal set of information about the zombie process (PID, termination status, resource usage information) in order to allow the parent to later perform a wait to obtain information about the child. As long as a zombie is not removed from the system via a wait, it will consume a slot in the kernel process table, and if this table fills, it will not be possible to create further processes. If a parent process terminates, then its &quot;zombie&quot; children (if any) are adopted by <b><a href="/docs/linux/man/1-init/">init</a></b>(1), (or by the nearest &quot;subreaper&quot; process as defined through the use of the <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) <b>PR_SET_CHILD_SUBREAPER</b> operation); <b><a href="/docs/linux/man/1-init/">init</a></b>(1) automatically performs a wait to remove the zombies.</p>
<p>POSIX.1-2001 specifies that if the disposition of <b>SIGCHLD</b> is set to <b>SIG_IGN</b> or the <b>SA_NOCLDWAIT</b> flag is set for <b>SIGCHLD</b> (see <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2)), then children that terminate do not become zombies and a call to <b>wait</b>() or <b>waitpid</b>() will block until all children have terminated, and then fail with <i>errno</i> set to <b>ECHILD</b>. (The original POSIX standard left the behavior of setting <b>SIGCHLD</b> to <b>SIG_IGN</b> unspecified. Note that even though the default disposition of <b>SIGCHLD</b> is &quot;ignore&quot;, explicitly setting the disposition to <b>SIG_IGN</b> results in different treatment of zombie process children.)</p>
<p>Linux 2.6 conforms to the POSIX requirements. However, Linux 2.4 (and earlier) does not: if a <b>wait</b>() or <b>waitpid</b>() call is made while <b>SIGCHLD</b> is being ignored, the call behaves just as though <b>SIGCHLD</b> were not being ignored, that is, the call blocks until the next child terminates and then returns the process ID and status of that child.</p> <h3>Linux notes</h3>
<p>In the Linux kernel, a kernel-scheduled thread is not a distinct construct from a process. Instead, a thread is simply a process that is created using the Linux-unique <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) system call; other routines such as the portable <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3) call are implemented using <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2). Before Linux 2.4, a thread was just a special case of a process, and as a consequence one thread could not wait on the children of another thread, even when the latter belongs to the same thread group. However, POSIX prescribes such functionality, and since Linux 2.4 a thread can, and by default will, wait on children of other threads in the same thread group.</p>
<p>The following Linux-specific <i>options</i> are for use with children created using <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2); they can also, since Linux 4.7, be used with <b>waitid</b>():</p>
<dl> 
<dt><b>__WCLONE</b></dt> 
<dd>Wait for &quot;clone&quot; children only. If omitted, then wait for &quot;non-clone&quot; children only. (A &quot;clone&quot; child is one which delivers no signal, or a signal other than <b>SIGCHLD</b> to its parent upon termination.) This option is ignored if <b>__WALL</b> is also specified.</dd> 
<dt><b>__WALL</b> (since Linux 2.4)</dt> 
<dd>Wait for all children, regardless of type (&quot;clone&quot; or &quot;non-clone&quot;).</dd> 
<dt><b>__WNOTHREAD</b> (since Linux 2.4)</dt> 
<dd>Do not wait for children of other threads in the same thread group. This was the default before Linux 2.4.</dd>
</dl>
<p>Since Linux 4.7, the <b>__WALL</b> flag is automatically implied if the child is being ptraced.</p> <h2>BUGS</h2>
<p>According to POSIX.1-2008, an application calling <b>waitid</b>() must ensure that <i>infop</i> points to a <i>siginfo_t</i> structure (i.e., that it is a non-null pointer). On Linux, if <i>infop</i> is NULL, <b>waitid</b>() succeeds, and returns the process ID of the waited-for child. Applications should avoid relying on this inconsistent, nonstandard, and unnecessary feature.</p> <h2>EXAMPLES</h2>
<p>The following program demonstrates the use of <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and <b>waitpid</b>(). The program creates a child process. If no command-line argument is supplied to the program, then the child suspends its execution using <b><a href="/docs/linux/man/2-pause/">pause</a></b>(2), to allow the user to send signals to the child. Otherwise, if a command-line argument is supplied, then the child exits immediately, using the integer supplied on the command line as the exit status. The parent process executes a loop that monitors the child using <b>waitpid</b>(), and uses the W*() macros described above to analyze the wait status value.</p>
<p>The following shell session demonstrates the use of the program:</p>

<pre>$<b> ./a.out &amp;</b>
Child PID is 32360
[1] 32359
$<b> kill -STOP 32360</b>
stopped by signal 19
$<b> kill -CONT 32360</b>
continued
$<b> kill -TERM 32360</b>
killed by signal 15
[1]+  Done                    ./a.out
$
</pre><h3>Program source</h3>

<pre>#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;sys/wait.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    int    wstatus;
    pid_t  cpid, w;
    cpid = fork();
    if (cpid == -1) {
        perror(&quot;fork&quot;);
        exit(EXIT_FAILURE);
    }
    if (cpid == 0) {            /* Code executed by child */
        printf(&quot;Child PID is %jd\n&quot;, (intmax_t) getpid());
        if (argc == 1)
            pause();                    /* Wait for signals */
        _exit(atoi(argv[1]));
    } else {                    /* Code executed by parent */
        do {
            w = waitpid(cpid, &amp;wstatus, WUNTRACED | WCONTINUED);
            if (w == -1) {
                perror(&quot;waitpid&quot;);
                exit(EXIT_FAILURE);
            }
            if (WIFEXITED(wstatus)) {
                printf(&quot;exited, status=%d\n&quot;, WEXITSTATUS(wstatus));
            } else if (WIFSIGNALED(wstatus)) {
                printf(&quot;killed by signal %d\n&quot;, WTERMSIG(wstatus));
            } else if (WIFSTOPPED(wstatus)) {
                printf(&quot;stopped by signal %d\n&quot;, WSTOPSIG(wstatus));
            } else if (WIFCONTINUED(wstatus)) {
                printf(&quot;continued\n&quot;);
            }
        } while (!WIFEXITED(wstatus) &amp;&amp; !WIFSIGNALED(wstatus));
        exit(EXIT_SUCCESS);
    }
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-wait4/">wait4</a></b>(2), <b>_exit</b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/5-core/">core</a></b>(5), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
