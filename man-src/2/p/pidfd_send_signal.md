---

title: "pidfd_send_signal(2)"
name: "pidfd_send_signal"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pidfd_send_signal/"
description: "pidfd_send_signal – send a signal to a process specified by a file descriptor"
---

<p>pidfd_send_signal – send a signal to a process specified by a file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/signal.h&gt;     /* Definition of SIG* constants */
#include &lt;signal.h&gt;           /* Definition of SI_* constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_pidfd_send_signal, int pidfd, int sig,
            siginfo_t *_Nullable info, unsigned int flags);</code></pre><p>Note: glibc provides no wrapper for pidfd_send_signal(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>pidfd_send_signal</b>() system call sends the signal <i>sig</i> to the target process referred to by <i>pidfd</i>, a PID file descriptor that refers to a process.</p>
<p>If the <i>info</i> argument points to a <i>siginfo_t</i> buffer, that buffer should be populated as described in <b><a href="/docs/linux/man/2-rt_sigqueueinfo/">rt_sigqueueinfo</a></b>(2).</p>
<p>If the <i>info</i> argument is a null pointer, this is equivalent to specifying a pointer to a <i>siginfo_t</i> buffer whose fields match the values that are implicitly supplied when a signal is sent using <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2):</p>

<dl> 
<dt>•</dt> 
<dd><i>si_signo</i> is set to the signal number;</dd> 
<dt>•</dt> 
<dd><i>si_errno</i> is set to 0;</dd> 
<dt>•</dt> 
<dd><i>si_code</i> is set to <b>SI_USER</b>;</dd> 
<dt>•</dt> 
<dd><i>si_pid</i> is set to the caller's PID; and</dd> 
<dt>•</dt> 
<dd><i>si_uid</i> is set to the caller's real user ID.</dd>
</dl>
<p>The calling process must either be in the same PID namespace as the process referred to by <i>pidfd</i>, or be in an ancestor of that namespace.</p>
<p>The <i>flags</i> argument allows to modify the scope of the signal. By default, the scope of the signal will be inferred from the <i>pidfd</i> argument. For example, if <i>pidfd</i> refers to a specific thread —i.e., the <i>pidfd</i> was created through <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2) using the <b>PIDFD_THREAD</b> flag or through <b><a href="/docs/linux/man/2-clone3/">clone3</a></b>(2) using the <b>CLONE_PIDFD</b> flag together with the <b>CLONE_THREAD</b> flag— then passing <i>pidfd</i> to <b><a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a></b>(2) and leaving the <i>flags</i> argument as <b>0</b> will cause the signal to be sent to the specific thread referenced by the <i>pidfd</i>.</p>
<dl> 
<dt><b>PIDFD_SIGNAL_THREAD</b> (since Linux 6.9)</dt> 
<dd>Ensure that the signal is sent to the specific thread referenced by <i>pidfd</i>.</dd> 
<dt><b>PIDFD_SIGNAL_THREAD_GROUP</b> (since Linux 6.9)</dt> 
<dd>If <i>pidfd</i> refers to a thread-group leader, ensure that the signal is sent to the thread-group, even if <i>pidfd</i> was created to refer to a specific thread.</dd> 
<dt><b>PIDFD_SIGNAL_PROCESS_GROUP</b> (since Linux 6.9)</dt> 
<dd>If <i>pidfd</i> refers to a process-group leader, ensure that the signal is sent to the process-group, even if <i>pidfd</i> was created to refer to a specific thread or to a thread-group leader.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>pidfd_send_signal</b>() returns 0. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>pidfd</i> is not a valid PID file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>sig</i> is not a valid signal.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The calling process is not in a PID namespace from which it can send a signal to the target process.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> is not valid.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process does not have permission to send the signal to the target process.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>pidfd</i> doesn't refer to the calling process, and <i>info.si_code</i> is invalid (see <b><a href="/docs/linux/man/2-rt_sigqueueinfo/">rt_sigqueueinfo</a></b>(2)).</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The target process does not exist (i.e., it has terminated and been waited on).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.1.</p> <h2>NOTES</h2> <h3>PID file descriptors</h3>
<p>The <i>pidfd</i> argument is a PID file descriptor, a file descriptor that refers to process. Such a file descriptor can be obtained in any of the following ways:</p>
<dl> 
<dt>•</dt> 
<dd>by opening a <i>/proc/</i>pid directory;</dd> 
<dt>•</dt> 
<dd>using <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2); or</dd> 
<dt>•</dt> 
<dd>via the PID file descriptor that is returned by a call to <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) or <b><a href="/docs/linux/man/2-clone3/">clone3</a></b>(2) that specifies the <b>CLONE_PIDFD</b> flag.</dd>
</dl>
<p>The <b>pidfd_send_signal</b>() system call allows the avoidance of race conditions that occur when using traditional interfaces (such as <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2)) to signal a process. The problem is that the traditional interfaces specify the target process via a process ID (PID), with the result that the sender may accidentally send a signal to the wrong process if the originally intended target process has terminated and its PID has been recycled for another process. By contrast, a PID file descriptor is a stable reference to a specific process; if that process terminates, <b>pidfd_send_signal</b>() fails with the error <b>ESRCH</b>.</p> <h2>EXAMPLES</h2>
<pre>#define _GNU_SOURCE
#include &lt;fcntl.h&gt;
#include &lt;limits.h&gt;
#include &lt;signal.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/syscall.h&gt;
#include &lt;unistd.h&gt;
static int
pidfd_send_signal(int pidfd, int sig, siginfo_t *info,
                  unsigned int flags)
{
    return syscall(SYS_pidfd_send_signal, pidfd, sig, info, flags);
}
int
main(int argc, char *argv[])
{
    int        pidfd, sig;
    char       path[PATH_MAX];
    siginfo_t  info;
    if (argc != 3) {
        fprintf(stderr, &quot;Usage: %s &lt;pid&gt; &lt;signal&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    sig = atoi(argv[2]);
    /* Obtain a PID file descriptor by opening the /proc/PID directory
       of the target process.  */
    snprintf(path, sizeof(path), &quot;/proc/%s&quot;, argv[1]);
    pidfd = open(path, O_RDONLY);
    if (pidfd == -1) {
        perror(&quot;open&quot;);
        exit(EXIT_FAILURE);
    }
    /* Populate a 'siginfo_t' structure for use with
       pidfd_send_signal().  */
    memset(&amp;info, 0, sizeof(info));
    info.si_code = SI_QUEUE;
    info.si_signo = sig;
    info.si_errno = 0;
    info.si_uid = getuid();
    info.si_pid = getpid();
    info.si_value.sival_int = 1234;
    /* Send the signal.  */
    if (pidfd_send_signal(pidfd, sig, &amp;info, 0) == -1) {
        perror(&quot;pidfd_send_signal&quot;);
        exit(EXIT_FAILURE);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2), <b><a href="/docs/linux/man/2-rt_sigqueueinfo/">rt_sigqueueinfo</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
