---

title: "sigaltstack(2)"
name: "sigaltstack"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sigaltstack/"
description: "sigaltstack – set and/or get signal stack context"
---

<p>sigaltstack – set and/or get signal stack context</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int sigaltstack(const stack_t *_Nullable restrict ss,
                stack_t *_Nullable restrict old_ss);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sigaltstack():</p><pre><code>    _XOPEN_SOURCE &gt;= 500
        || /* Since glibc 2.12: */ _POSIX_C_SOURCE &gt;= 200809L
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>sigaltstack</b>() allows a thread to define a new alternate signal stack and/or retrieve the state of an existing alternate signal stack. An alternate signal stack is used during the execution of a signal handler if the establishment of that handler (see <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2)) requested it.</p>
<p>The normal sequence of events for using an alternate signal stack is the following:</p>
<dl> 
<dt>1.</dt> 
<dd>Allocate an area of memory to be used for the alternate signal stack.</dd> 
<dt>2.</dt> 
<dd>Use <b>sigaltstack</b>() to inform the system of the existence and location of the alternate signal stack.</dd> 
<dt>3.</dt> 
<dd>When establishing a signal handler using <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), inform the system that the signal handler should be executed on the alternate signal stack by specifying the <b>SA_ONSTACK</b> flag.</dd>
</dl>
<p>The <i>ss</i> argument is used to specify a new alternate signal stack, while the <i>old_ss</i> argument is used to retrieve information about the currently established signal stack. If we are interested in performing just one of these tasks, then the other argument can be specified as NULL.</p>
<p>The <i>stack_t</i> type used to type the arguments of this function is defined as follows:</p>

<pre>typedef struct {
    void  *ss_sp;     /* Base address of stack */
    int    ss_flags;  /* Flags */
    size_t ss_size;   /* Number of bytes in stack */
} stack_t;
</pre><p>To establish a new alternate signal stack, the fields of this structure are set as follows:</p>
<dl> 
<dt><i>ss.ss_flags</i></dt> 
<dd>This field contains either 0, or the following flag:</dd>
</dl> <dl> 
<dt><b>SS_AUTODISARM</b> (since Linux 4.7)</dt> 
<dd>Clear the alternate signal stack settings on entry to the signal handler. When the signal handler returns, the previous alternate signal stack settings are restored.</dd>
<dd>This flag was added in order to make it safe to switch away from the signal handler with <b><a href="/docs/linux/man/3-swapcontext/">swapcontext</a></b>(3). Without this flag, a subsequently handled signal will corrupt the state of the switched-away signal handler. On kernels where this flag is not supported, <b>sigaltstack</b>() fails with the error <b>EINVAL</b> when this flag is supplied.</dd></dl> <dl> 
<dt><i>ss.ss_sp</i></dt> 
<dd>This field specifies the starting address of the stack. When a signal handler is invoked on the alternate stack, the kernel automatically aligns the address given in <i>ss.ss_sp</i> to a suitable address boundary for the underlying hardware architecture.</dd> 
<dt><i>ss.ss_size</i></dt> 
<dd>This field specifies the size of the stack. The constant <b>SIGSTKSZ</b> is defined to be large enough to cover the usual size requirements for an alternate signal stack, and the constant <b>MINSIGSTKSZ</b> defines the minimum size required to execute a signal handler.</dd>
</dl>
<p>To disable an existing stack, specify <i>ss.ss_flags</i> as <b>SS_DISABLE</b>. In this case, the kernel ignores any other flags in <i>ss.ss_flags</i> and the remaining fields in <i>ss</i>.</p>
<p>If <i>old_ss</i> is not NULL, then it is used to return information about the alternate signal stack which was in effect prior to the call to <b>sigaltstack</b>(). The <i>old_ss.ss_sp</i> and <i>old_ss.ss_size</i> fields return the starting address and size of that stack. The <i>old_ss.ss_flags</i> may return either of the following values:</p>
<dl> 
<dt><b>SS_ONSTACK</b></dt> 
<dd>The thread is currently executing on the alternate signal stack. (Note that it is not possible to change the alternate signal stack if the thread is currently executing on it.)</dd> 
<dt><b>SS_DISABLE</b></dt> 
<dd>The alternate signal stack is currently disabled.</dd>
<dd>Alternatively, this value is returned if the thread is currently executing on an alternate signal stack that was established using the <b>SS_AUTODISARM</b> flag. In this case, it is safe to switch away from the signal handler with <b><a href="/docs/linux/man/3-swapcontext/">swapcontext</a></b>(3). It is also possible to set up a different alternative signal stack using a further call to <b>sigaltstack</b>().</dd></dl>
<dl> 
<dt><b>SS_AUTODISARM</b></dt> 
<dd>The alternate signal stack has been marked to be autodisarmed as described above.</dd>
</dl>
<p>By specifying <i>ss</i> as NULL, and <i>old_ss</i> as a non-NULL value, one can obtain the current settings for the alternate signal stack without changing them.</p> <h2>RETURN VALUE</h2>
<p><b>sigaltstack</b>() returns 0 on success, or -1 on failure with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>Either <i>ss</i> or <i>old_ss</i> is not NULL and points to an area outside of the process's address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>ss</i> is not NULL and the <i>ss_flags</i> field contains an invalid flag.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The specified size of the new alternate signal stack <i>ss.ss_size</i> was less than <b>MINSIGSTKSZ</b>.</dd> 
<dt><b>EPERM</b></dt> 
<dd>An attempt was made to change the alternate signal stack while it was active (i.e., the thread was already executing on the current alternate signal stack).</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sigaltstack ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p>
<p><b>SS_AUTODISARM</b> is a Linux extension.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SUSv2, SVr4.</p> <h2>NOTES</h2>
<p>The most common usage of an alternate signal stack is to handle the <b>SIGSEGV</b> signal that is generated if the space available for the standard stack is exhausted: in this case, a signal handler for <b>SIGSEGV</b> cannot be invoked on the standard stack; if we wish to handle it, we must use an alternate signal stack.</p>
<p>Establishing an alternate signal stack is useful if a thread expects that it may exhaust its standard stack. This may occur, for example, because the stack grows so large that it encounters the upwardly growing heap, or it reaches a limit established by a call to <i>setrlimit(RLIMIT_STACK, &amp;rlim)</i>. If the standard stack is exhausted, the kernel sends the thread a <b>SIGSEGV</b> signal. In these circumstances the only way to catch this signal is on an alternate signal stack.</p>
<p>On most hardware architectures supported by Linux, stacks grow downward. <b>sigaltstack</b>() automatically takes account of the direction of stack growth.</p>
<p>Functions called from a signal handler executing on an alternate signal stack will also use the alternate signal stack. (This also applies to any handlers invoked for other signals while the thread is executing on the alternate signal stack.) Unlike the standard stack, the system does not automatically extend the alternate signal stack. Exceeding the allocated size of the alternate signal stack will lead to unpredictable results.</p>
<p>A successful call to <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) removes any existing alternate signal stack. A child process created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) inherits a copy of its parent's alternate signal stack settings. The same is also true for a child process created using <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), unless the clone flags include <b>CLONE_VM</b> and do not include <b>CLONE_VFORK</b>, in which case any alternate signal stack that was established in the parent is disabled in the child process.</p>
<p><b>sigaltstack</b>() supersedes the older <b>sigstack</b>() call. For backward compatibility, glibc also provides <b>sigstack</b>(). All new applications should be written using <b>sigaltstack</b>().</p> <h3>History</h3>
<p>4.2BSD had a <b>sigstack</b>() system call. It used a slightly different struct, and had the major disadvantage that the caller had to know the direction of stack growth.</p> <h2>BUGS</h2>
<p>In Linux 2.2 and earlier, the only flag that could be specified in <i>ss.sa_flags</i> was <b>SS_DISABLE</b>. In the lead up to the release of the Linux 2.4 kernel, a change was made to allow <b>sigaltstack</b>() to allow <i>ss.ss_flags==SS_ONSTACK</i> with the same meaning as <i>ss.ss_flags==0</i> (i.e., the inclusion of <b>SS_ONSTACK</b> in <i>ss.ss_flags</i> is a no-op). On other implementations, and according to POSIX.1, <b>SS_ONSTACK</b> appears only as a reported flag in <i>old_ss.ss_flags</i>. On Linux, there is no need ever to specify <b>SS_ONSTACK</b> in <i>ss.ss_flags</i>, and indeed doing so should be avoided on portability grounds: various other systems give an error if <b>SS_ONSTACK</b> is specified in <i>ss.ss_flags</i>.</p> <h2>EXAMPLES</h2>
<p>The following code segment demonstrates the use of <b>sigaltstack</b>() (and <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2)) to install an alternate signal stack that is employed by a handler for the <b>SIGSEGV</b> signal:</p>

<pre>stack_t ss;
ss.ss_sp = malloc(SIGSTKSZ);
if (ss.ss_sp == NULL) {
    perror(&quot;malloc&quot;);
    exit(EXIT_FAILURE);
}
ss.ss_size = SIGSTKSZ;
ss.ss_flags = 0;
if (sigaltstack(&amp;ss, NULL) == -1) {
    perror(&quot;sigaltstack&quot;);
    exit(EXIT_FAILURE);
}
sa.sa_flags = SA_ONSTACK;
sa.sa_handler = handler();      /* Address of a signal handler */
sigemptyset(&amp;sa.sa_mask);
if (sigaction(SIGSEGV, &amp;sa, NULL) == -1) {
    perror(&quot;sigaction&quot;);
    exit(EXIT_FAILURE);
}
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/3-siglongjmp/">siglongjmp</a></b>(3), <b><a href="/docs/linux/man/3-sigsetjmp/">sigsetjmp</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
