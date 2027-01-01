---
title: "wait6(2)"
name: "wait6"
section: "2"
letter: "w"
url: "/docs/linux/man/2-wait6/"
description: "wait, waitid, waitpid, wait3, wait4, wait6 – wait for processes to change status"
---

<p><code>wait</code>, <code>waitid</code>, <code>waitpid</code>, <code>wait3</code>, <code>wait4</code>, <code>wait6</code> – wait for processes to change status</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/wait.h&gt;
pid_t
wait(int *status);
pid_t
waitpid(pid_t wpid, int *status, int options);
#include &lt;signal.h&gt;
int
waitid(idtype_t idtype, id_t id, siginfo_t *info, int options);
#include &lt;sys/time.h&gt;
#include &lt;sys/resource.h&gt;
pid_t
wait3(int *status, int options, struct rusage *rusage);
pid_t
wait4(pid_t wpid, int *status, int options, struct rusage *rusage);
pid_t
wait6(idtype_t idtype, id_t id, int *status, int options, struct __wrusage *wrusage, siginfo_t *infop);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>wait</code>() function suspends execution of its calling thread until <var>status</var> information is available for a child process or a signal is received. On return from a successful <code>wait</code>() call, the <var>status</var> area contains information about the process that reported a status change as defined below.</p>
<p>The <code>wait4</code>() and <code>wait6</code>() system calls provide a more general interface for programs that need to wait for specific child processes, that need resource utilization statistics accumulated by child processes, or that require options. The other wait functions are implemented using either <code>wait4</code>() or <code>wait6</code>().</p>
<p>The <code>wait6</code>() function is the most general function in this family and its distinct features are:</p>
<p>All of the desired process statuses to be waited on must be explicitly specified in <var>options</var>. The <code>wait</code>(), <code>waitpid</code>(), <code>wait3</code>(), and <code>wait4</code>() functions all implicitly wait for exited and trapped processes, but the <code>waitid</code>() and <code>wait6</code>() functions require the corresponding <code>WEXITED</code> and <code>WTRAPPED</code> flags to be explicitly specified. This allows waiting for processes which have experienced other status changes without having to also handle the exit status from terminated processes.</p>
<p>The <code>wait6</code>() function accepts a <var>wrusage</var> argument which points to a structure defined as:</p> <pre>struct __wrusage {
	struct rusage   wru_self;
	struct rusage   wru_children;
};</pre> <p>This allows the calling process to collect resource usage statistics from both its own child process as well as from its grand children. When no resource usage statistics are needed this pointer can be <code>NULL</code>.</p>
<p>The last argument <var>infop</var> must be either <code>NULL</code> or a pointer to a <var>siginfo_t</var> structure. If non-<code>NULL</code>, the structure is filled with the same data as for a <code>SIGCHLD</code> signal delivered when the process changed state.</p>
<p>The set of child processes to be queried is specified by the arguments <var>idtype</var> and <var>id</var>. The separate <var>idtype</var> and <var>id</var> arguments support many other types of identifiers in addition to process IDs and process group IDs.</p>
<ul> <li>If <var>idtype</var> is <code>P_PID</code>, <code>waitid</code>() and <code>wait6</code>() wait for the child process with a process ID equal to <code>(pid_t)id</code>.</li> <li>If <var>idtype</var> is <code>P_PGID</code>, <code>waitid</code>() and <code>wait6</code>() wait for the child process with a process group ID equal to <code>(pid_t)id</code>.</li> <li>If <var>idtype</var> is <code>P_ALL</code>, <code>waitid</code>() and <code>wait6</code>() wait for any child process and the <code>id</code> is ignored.</li> <li>If <var>idtype</var> is <code>P_PID</code> or <code>P_PGID</code> and the <code>id</code> is zero, <code>waitid</code>() and <code>wait6</code>() wait for any child process in the same process group as the caller.</li>
</ul>
<p>Non-standard identifier types supported by this implementation of <code>waitid</code>() and <code>wait6</code>() are:</p>
<dl> 
<dt><code>P_UID</code></dt> 
<dd>Wait for processes whose effective user ID is equal to <code>(uid_t)</code> <var>id</var>.</dd> 
<dt><code>P_GID</code></dt> 
<dd>Wait for processes whose effective group ID is equal to <code>(gid_t)</code> <var>id</var>.</dd> 
<dt><code>P_SID</code></dt> 
<dd>Wait for processes whose session ID is equal to <var>id</var>. If the child process started its own session, its session ID will be the same as its process ID. Otherwise the session ID of a child process will match the caller's session ID.</dd> 
<dt><code>P_JAILID</code></dt> 
<dd>Waits for processes within a jail whose jail identifier is equal to <var>id</var>.</dd>
</dl>
<p>For the <code>waitpid</code>() and <code>wait4</code>() functions, the single <var>wpid</var> argument specifies the set of child processes for which to wait.</p>
<ul> <li>If <var>wpid</var> is -1, the call waits for any child process.</li> <li>If <var>wpid</var> is 0, the call waits for any child process in the process group of the caller.</li> <li>If <var>wpid</var> is greater than zero, the call waits for the process with process ID <var>wpid</var>.</li> <li>If <var>wpid</var> is less than -1, the call waits for any process whose process group ID equals the absolute value of <var>wpid</var>.</li>
</ul>
<p>The <var>status</var> argument is defined below.</p>
<p>The <var>options</var> argument contains the bitwise OR of any of the following options.</p>
<dl> 
<dt><code>WCONTINUED</code></dt> 
<dd>Report the status of selected processes that have continued from a job control stop by receiving a <code>SIGCONT</code> signal.</dd> 
<dt><code>WNOHANG</code></dt> 
<dd>Do not block when there are no processes wishing to report status.</dd> 
<dt><code>WUNTRACED</code></dt> 
<dd>Report the status of selected processes which are stopped due to a <code>SIGTTIN</code>, <code>SIGTTOU</code>, <code>SIGTSTP</code>, or <code>SIGSTOP</code> signal.</dd> 
<dt><code>WSTOPPED</code></dt> 
<dd>An alias for <code>WUNTRACED</code>.</dd> 
<dt><code>WTRAPPED</code></dt> 
<dd>Report the status of selected processes which are being traced via <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2) and have trapped or reached a breakpoint. This flag is implicitly set for the functions <code>wait</code>(), <code>waitpid</code>(), <code>wait3</code>(), and <code>wait4</code>(). <br/> For the <code>waitid</code>() and <code>wait6</code>() functions, the flag has to be explicitly included in <var>options</var> if status reports from trapped processes are expected.</dd> 
<dt><code>WEXITED</code></dt> 
<dd>Report the status of selected processes which have terminated. This flag is implicitly set for the functions <code>wait</code>(), <code>waitpid</code>(), <code>wait3</code>(), and <code>wait4</code>(). <br/> For the <code>waitid</code>() and <code>wait6</code>() functions, the flag has to be explicitly included in <var>options</var> if status reports from terminated processes are expected.</dd> 
<dt><code>WNOWAIT</code></dt> 
<dd>Keep the process whose status is returned in a waitable state. The process may be waited for again after this call completes.</dd>
</dl>
<p>For the <code>waitid</code>() and <code>wait6</code>() functions, at least one of the options <code>WEXITED</code>, <code>WUNTRACED</code>, <code>WSTOPPED</code>, <code>WTRAPPED</code>, or <code>WCONTINUED</code> must be specified. Otherwise there will be no events for the call to report. To avoid hanging indefinitely in such a case these functions return -1 with <code>errno</code> set to <code>EINVAL</code>.</p>
<p>If <var>rusage</var> is non-NULL, a summary of the resources used by the terminated process and all its children is returned.</p>
<p>If <var>wrusage</var> is non-NULL, separate summaries are returned for the resources used by the terminated process and the resources used by all its children.</p>
<p>If <var>infop</var> is non-NULL, a <code>siginfo_t</code> structure is returned with the <var>si_signo</var> field set to <code>SIGCHLD</code> and the <var>si_pid</var> field set to the process ID of the process reporting status. For the exited process, the <var>si_status</var> field of the <code>siginfo_t</code> structure contains the full 32 bit exit status passed to _exit(2); the <var>status</var> argument of other calls only returns 8 lowest bits of the exit status.</p>
<p>When the <code>WNOHANG</code> option is specified and no processes wish to report status, <code>waitid</code>() sets the <var>si_signo</var> and <var>si_pid</var> fields in <var>infop</var> to zero. Checking these fields is the only way to know if a status change was reported.</p>
<p>When the <code>WNOHANG</code> option is specified and no processes wish to report status, <code>wait4</code>() and <code>wait6</code>() return a process id of 0.</p>
<p>The <code>wait</code>() call is the same as <code>wait4</code>() with a <var>wpid</var> value of -1, with an <var>options</var> value of zero, and a <var>rusage</var> value of <code>NULL</code>. The <code>waitpid</code>() function is identical to <code>wait4</code>() with an <var>rusage</var> value of <code>NULL</code>. The older <code>wait3</code>() call is the same as <code>wait4</code>() with a <var>wpid</var> value of -1. The <code>wait4</code>() function is identical to <code>wait6</code>() with the flags <code>WEXITED</code> and <code>WTRAPPED</code> set in <var>options</var> and <var>infop</var> set to <code>NULL</code>.</p>
<p>The following macros may be used to test the current status of the process. Exactly one of the following four macros will evaluate to a non-zero (true) value:</p>
<dl> 
<dt><code>WIFCONTINUED</code>(<var>status</var>)</dt> 
<dd>True if the process has not terminated, and has continued after a job control stop. This macro can be true only if the wait call specified the <code>WCONTINUED</code> option.</dd> 
<dt><code>WIFEXITED</code>(<var>status</var>)</dt> 
<dd>True if the process terminated normally by a call to _exit(2) or <a href="/docs/linux/man/3-exit/">exit</a>(3).</dd> 
<dt><code>WIFSIGNALED</code>(<var>status</var>)</dt> 
<dd>True if the process terminated due to receipt of a signal.</dd> 
<dt><code>WIFSTOPPED</code>(<var>status</var>)</dt> 
<dd>True if the process has not terminated, but has stopped and can be restarted. This macro can be true only if the wait call specified the <code>WUNTRACED</code> option or if the child process is being traced (see <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2)).</dd>
</dl>
<p>Depending on the values of those macros, the following macros produce the remaining status information about the child process:</p>
<dl> 
<dt><code>WEXITSTATUS</code>(<var>status</var>)</dt> 
<dd>If <code>WIFEXITED</code>(<var>status</var>) is true, evaluates to the low-order 8 bits of the argument passed to _exit(2) or <a href="/docs/linux/man/3-exit/">exit</a>(3) by the child.</dd> 
<dt><code>WTERMSIG</code>(<var>status</var>)</dt> 
<dd>If <code>WIFSIGNALED</code>(<var>status</var>) is true, evaluates to the number of the signal that caused the termination of the process.</dd> 
<dt><code>WCOREDUMP</code>(<var>status</var>)</dt> 
<dd>If <code>WIFSIGNALED</code>(<var>status</var>) is true, evaluates as true if the termination of the process was accompanied by the creation of a core file containing an image of the process when the signal was received.</dd> 
<dt><code>WSTOPSIG</code>(<var>status</var>)</dt> 
<dd>If <code>WIFSTOPPED</code>(<var>status</var>) is true, evaluates to the number of the signal that caused the process to stop.</dd>
</dl> <h2>NOTES</h2>
<p>See <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2) for a list of termination signals. A status of 0 indicates normal termination.</p>
<p>If a parent process terminates without waiting for all of its child processes to terminate, the remaining child processes are re-assigned to the reaper of the exiting process as the parent, see procctl(2) <code>PROC_REAP_ACQUIRE</code>. If no specific reaper was assigned, the process with ID 1, the init process, becomes the parent of the orphaned children by default.</p>
<p>If a signal is caught while any of the <code>wait</code>() calls are pending, the call may be interrupted or restarted when the signal-catching routine returns, depending on the options in effect for the signal; see discussion of <code>SA_RESTART</code> in <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2).</p>
<p>The implementation queues one <code>SIGCHLD</code> signal for each child process whose status has changed; if <code>wait</code>() returns because the status of a child process is available, the pending SIGCHLD signal associated with the process ID of the child process will be discarded. Any other pending <code>SIGCHLD</code> signals remain pending.</p>
<p>If <code>SIGCHLD</code> is blocked and <code>wait</code>() returns because the status of a child process is available, the pending <code>SIGCHLD</code> signal will be cleared unless another status of the child process is available.</p> <h2>RETURN VALUES</h2>
<p>If <code>wait</code>() returns due to a stopped, continued, or terminated child process, the process ID of the child is returned to the calling process. Otherwise, a value of -1 is returned and <var>errno</var> is set to indicate the error.</p>
<p>If <code>wait6</code>(), <code>wait4</code>(), <code>wait3</code>(), or <code>waitpid</code>() returns due to a stopped, continued, or terminated child process, the process ID of the child is returned to the calling process. If there are no children not previously awaited, -1 is returned with <var>errno</var> set to <code>ECHILD</code>. Otherwise, if <code>WNOHANG</code> is specified and there are no stopped, continued or exited children, 0 is returned. If an error is detected or a caught signal aborts the call, a value of -1 is returned and <var>errno</var> is set to indicate the error.</p>
<p>If <code>waitid</code>() returns because one or more processes have a state change to report, 0 is returned. If an error is detected, a value of -1 is returned and <var>errno</var> is set to indicate the error. If <code>WNOHANG</code> is specified and there are no stopped, continued or exited children, 0 is returned. The <var>si_signo</var> and <var>si_pid</var> fields of <var>infop</var> must be checked against zero to determine if a process reported status.</p>
<p>The <code>wait</code>() family of functions will not return a child process created with pdfork(2) unless specifically directed to do so by specifying its process ID.</p> <h2>ERRORS</h2>
<p>The <code>wait</code>() function will fail and return immediately if:</p>
<dl> 
<dt>[<code>ECHILD</code>]</dt> 
<dd>The calling process has no existing unwaited-for child processes.</dd> 
<dt>[<code>ECHILD</code>]</dt> 
<dd>No status from the terminated child process is available because the calling process has asked the system to discard such status by ignoring the signal <code>SIGCHLD</code> or setting the flag <code>SA_NOCLDWAIT</code> for that signal.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>status</var> or <var>rusage</var> argument points to an illegal address. (May not be detected before exit of a child process.)</dd> 
<dt>[<code>EINTR</code>]</dt> 
<dd>The call was interrupted by a caught signal, or the signal did not have the <code>SA_RESTART</code> flag set.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An invalid value was specified for <var>options</var>, or <var>idtype</var> and <var>id</var> do not specify a valid set of processes.</dd>
</dl> <h2>SEE ALSO</h2>
<p>_exit(2), procctl(2), <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2), <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2), <a href="/docs/linux/man/3-exit/">exit</a>(3), siginfo(3)</p> <h2>STANDARDS</h2>
<p>The <code>wait</code>(), <code>waitpid</code>(), and <code>waitid</code>() functions are defined by POSIX; <code>wait6</code>(), <code>wait4</code>(), and <code>wait3</code>() are not specified by POSIX. The <code>WCOREDUMP</code>() macro is an extension to the POSIX interface.</p>
<p>The ability to use the <code>WNOWAIT</code> flag with <code>waitpid</code>() is an extension; POSIX only permits this flag with <code>waitid</code>().</p> <h2>HISTORY</h2>
<p>The <code>wait</code>() function appeared in Version 1 AT&amp;T UNIX.</p>
