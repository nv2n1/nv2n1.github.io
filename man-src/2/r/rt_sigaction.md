---

title: "rt_sigaction(2)"
name: "rt_sigaction"
section: "2"
letter: "r"
url: "/docs/linux/man/2-rt_sigaction/"
description: "sigaction, rt_sigaction – examine and change a signal action"
---

<p>sigaction, rt_sigaction – examine and change a signal action</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
int sigaction(int signum,
              const struct sigaction *_Nullable restrict act,
              struct sigaction *_Nullable restrict oldact);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sigaction():</p><pre><code>    _POSIX_C_SOURCE</code></pre><p>siginfo_t:</p><pre><code>    _POSIX_C_SOURCE &gt;= 199309L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sigaction</b>() system call is used to change the action taken by a process on receipt of a specific signal. (See <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7) for an overview of signals.)</p>
<p><i>signum</i> specifies the signal and can be any valid signal except <b>SIGKILL</b> and <b>SIGSTOP</b>.</p>
<p>If <i>act</i> is non-NULL, the new action for signal <i>signum</i> is installed from <i>act</i>. If <i>oldact</i> is non-NULL, the previous action is saved in <i>oldact</i>.</p>
<p>The <i>sigaction</i> structure is defined as something like:</p>

<pre>struct sigaction {
    void     (*sa_handler)(int);
    void     (*sa_sigaction)(int, siginfo_t *, void *);
    sigset_t   sa_mask;
    int        sa_flags;
    void     (*sa_restorer)(void);
};
</pre><p>On some architectures a union is involved: do not assign to both <i>sa_handler</i> and <i>sa_sigaction</i>.</p>
<p>The <i>sa_restorer</i> field is not intended for application use. (POSIX does not specify a <i>sa_restorer</i> field.) Some further details of the purpose of this field can be found in <b><a href="/docs/linux/man/2-sigreturn/">sigreturn</a></b>(2).</p>
<p><i>sa_handler</i> specifies the action to be associated with <i>signum</i> and can be one of the following:</p>
<dl> 
<dt>•</dt> 
<dd><b>SIG_DFL</b> for the default action.</dd> 
<dt>•</dt> 
<dd><b>SIG_IGN</b> to ignore this signal.</dd> 
<dt>•</dt> 
<dd>A pointer to a signal handling function. This function receives the signal number as its only argument.</dd>
</dl>
<p>If <b>SA_SIGINFO</b> is specified in <i>sa_flags</i>, then <i>sa_sigaction</i> (instead of <i>sa_handler</i>) specifies the signal-handling function for <i>signum</i>. This function receives three arguments, as described below.</p>
<p><i>sa_mask</i> specifies a mask of signals which should be blocked (i.e., added to the signal mask of the thread in which the signal handler is invoked) during execution of the signal handler. In addition, the signal which triggered the handler will be blocked, unless the <b>SA_NODEFER</b> flag is used.</p>
<p><i>sa_flags</i> specifies a set of flags which modify the behavior of the signal. It is formed by the bitwise OR of zero or more of the following:</p>
<dl> 
<dt><b>SA_NOCLDSTOP</b></dt> 
<dd>If <i>signum</i> is <b>SIGCHLD</b>, do not receive notification when child processes stop (i.e., when they receive one of <b>SIGSTOP</b>, <b>SIGTSTP</b>, <b>SIGTTIN</b>, or <b>SIGTTOU</b>) or resume (i.e., they receive <b>SIGCONT</b>) (see <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2)). This flag is meaningful only when establishing a handler for <b>SIGCHLD</b>.</dd> 
<dt><b>SA_NOCLDWAIT</b> (since Linux 2.6)</dt> 
<dd>If <i>signum</i> is <b>SIGCHLD</b>, do not transform children into zombies when they terminate. See also <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2). This flag is meaningful only when establishing a handler for <b>SIGCHLD</b>, or when setting that signal's disposition to <b>SIG_DFL</b>.</dd>
<dd>If the <b>SA_NOCLDWAIT</b> flag is set when establishing a handler for <b>SIGCHLD</b>, POSIX.1 leaves it unspecified whether a <b>SIGCHLD</b> signal is generated when a child process terminates. On Linux, a <b>SIGCHLD</b> signal is generated in this case; on some other implementations, it is not.</dd></dl>
<dl> 
<dt><b>SA_NODEFER</b></dt> 
<dd>Do not add the signal to the thread's signal mask while the handler is executing, unless the signal is specified in <i>act.sa_mask</i>. Consequently, a further instance of the signal may be delivered to the thread while it is executing the handler. This flag is meaningful only when establishing a signal handler.</dd>
<dd><b>SA_NOMASK</b> is an obsolete, nonstandard synonym for this flag.</dd></dl>
<dl> 
<dt><b>SA_ONSTACK</b></dt> 
<dd>Call the signal handler on an alternate signal stack provided by <b><a href="/docs/linux/man/2-sigaltstack/">sigaltstack</a></b>(2). If an alternate stack is not available, the default stack will be used. This flag is meaningful only when establishing a signal handler.</dd> 
<dt><b>SA_RESETHAND</b></dt> 
<dd>Restore the signal action to the default upon entry to the signal handler. This flag is meaningful only when establishing a signal handler.</dd>
<dd><b>SA_ONESHOT</b> is an obsolete, nonstandard synonym for this flag.</dd></dl>
<dl> 
<dt><b>SA_RESTART</b></dt> 
<dd>Provide behavior compatible with BSD signal semantics by making certain system calls restartable across signals. This flag is meaningful only when establishing a signal handler. See <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7) for a discussion of system call restarting.</dd> 
<dt><b>SA_RESTORER</b></dt> 
<dd><i>Not intended for application use</i>. This flag is used by C libraries to indicate that the <i>sa_restorer</i> field contains the address of a &quot;signal trampoline&quot;. See <b><a href="/docs/linux/man/2-sigreturn/">sigreturn</a></b>(2) for more details.</dd> 
<dt><b>SA_SIGINFO</b> (since Linux 2.2)</dt> 
<dd>The signal handler takes three arguments, not one. In this case, <i>sa_sigaction</i> should be set instead of <i>sa_handler</i>. This flag is meaningful only when establishing a signal handler.</dd> 
<dt><b>SA_UNSUPPORTED</b> (since Linux 5.11)</dt> 
<dd>Used to dynamically probe for flag bit support.</dd>
<dd>If an attempt to register a handler succeeds with this flag set in <i>act-&gt;sa_flags</i> alongside other flags that are potentially unsupported by the kernel, and an immediately subsequent <b>sigaction</b>() call specifying the same signal number and with a non-NULL <i>oldact</i> argument yields <b>SA_UNSUPPORTED</b> <i>clear</i> in <i>oldact-&gt;sa_flags</i>, then <i>oldact-&gt;sa_flags</i> may be used as a bitmask describing which of the potentially unsupported flags are, in fact, supported. See the section &quot;Dynamically probing for flag bit support&quot; below for more details.</dd></dl>
<dl> 
<dt><b>SA_EXPOSE_TAGBITS</b> (since Linux 5.11)</dt> 
<dd>Normally, when delivering a signal, an architecture-specific set of tag bits are cleared from the <i>si_addr</i> field of <i>siginfo_t</i>. If this flag is set, an architecture-specific subset of the tag bits will be preserved in <i>si_addr</i>.</dd>
<dd>Programs that need to be compatible with Linux versions older than 5.11 must use <b>SA_UNSUPPORTED</b> to probe for support.</dd></dl> <h3>The siginfo_t argument to a SA_SIGINFO handler</h3>
<p>When the <b>SA_SIGINFO</b> flag is specified in <i>act.sa_flags</i>, the signal handler address is passed via the <i>act.sa_sigaction</i> field. This handler takes three arguments, as follows:</p>

<pre>void
handler(int sig, siginfo_t *info, void *ucontext)
{
    ...
}
</pre><p>These three arguments are as follows</p>
<dl> 
<dt><i>sig</i></dt> 
<dd>The number of the signal that caused invocation of the handler.</dd> 
<dt><i>info</i></dt> 
<dd>A pointer to a <i>siginfo_t</i>, which is a structure containing further information about the signal, as described below.</dd> 
<dt><i>ucontext</i></dt> 
<dd>This is a pointer to a <i>ucontext_t</i> structure, cast to <i>void *</i>. The structure pointed to by this field contains signal context information that was saved on the user-space stack by the kernel; for details, see <b><a href="/docs/linux/man/2-sigreturn/">sigreturn</a></b>(2). Further information about the <i>ucontext_t</i> structure can be found in <b><a href="/docs/linux/man/3-getcontext/">getcontext</a></b>(3) and <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7). Commonly, the handler function doesn't make any use of the third argument.</dd>
</dl>
<p>The <i>siginfo_t</i> data type is a structure with the following fields:</p>

<pre>siginfo_t {
    int      si_signo;     /* Signal number */
    int      si_errno;     /* An errno value */
    int      si_code;      /* Signal code */
    int      si_trapno;    /* Trap number that caused
                              hardware-generated signal
                              (unused on most architectures) */
    pid_t    si_pid;       /* Sending process ID */
    uid_t    si_uid;       /* Real user ID of sending process */
    int      si_status;    /* Exit value or signal */
    clock_t  si_utime;     /* User time consumed */
    clock_t  si_stime;     /* System time consumed */
    union sigval si_value; /* Signal value */
    int      si_int;       /* POSIX.1b signal */
    void    *si_ptr;       /* POSIX.1b signal */
    int      si_overrun;   /* Timer overrun count;
                              POSIX.1b timers */
    int      si_timerid;   /* Timer ID; POSIX.1b timers */
    void    *si_addr;      /* Memory location which caused fault */
    long     si_band;      /* Band event (was <i>int</i> in
                              glibc 2.3.2 and earlier) */
    int      si_fd;        /* File descriptor */
    short    si_addr_lsb;  /* Least significant bit of address
                              (since Linux 2.6.32) */
    void    *si_lower;     /* Lower bound when address violation
                              occurred (since Linux 3.19) */
    void    *si_upper;     /* Upper bound when address violation
                              occurred (since Linux 3.19) */
    int      si_pkey;      /* Protection key on PTE that caused
                              fault (since Linux 4.6) */
    void    *si_call_addr; /* Address of system call instruction
                              (since Linux 3.5) */
    int      si_syscall;   /* Number of attempted system call
                              (since Linux 3.5) */
    unsigned int si_arch;  /* Architecture of attempted system call
                              (since Linux 3.5) */
}
</pre><p><i>si_signo</i>, <i>si_errno</i> and <i>si_code</i> are defined for all signals. (<i>si_errno</i> is generally unused on Linux.) The rest of the struct may be a union, so that one should read only the fields that are meaningful for the given signal:</p>
<dl> 
<dt>•</dt> 
<dd>Signals sent with <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2) and <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3) fill in <i>si_pid</i> and <i>si_uid</i>. In addition, signals sent with <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3) fill in <i>si_int</i> and <i>si_ptr</i> with the values specified by the sender of the signal; see <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3) for more details.</dd> 
<dt>•</dt> 
<dd>Signals sent by POSIX.1b timers (since Linux 2.6) fill in <i>si_overrun</i> and <i>si_timerid</i>. The <i>si_timerid</i> field is an internal ID used by the kernel to identify the timer; it is not the same as the timer ID returned by <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2). The <i>si_overrun</i> field is the timer overrun count; this is the same information as is obtained by a call to <b><a href="/docs/linux/man/2-timer_getoverrun/">timer_getoverrun</a></b>(2). These fields are nonstandard Linux extensions.</dd> 
<dt>•</dt> 
<dd>Signals sent for message queue notification (see the description of <b>SIGEV_SIGNAL</b> in <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3)) fill in <i>si_int</i>/<i>si_ptr</i>, with the <i>sigev_value</i> supplied to <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3); <i>si_pid</i>, with the process ID of the message sender; and <i>si_uid</i>, with the real user ID of the message sender.</dd> 
<dt>•</dt> 
<dd><b>SIGCHLD</b> fills in <i>si_pid</i>, <i>si_uid</i>, <i>si_status</i>, <i>si_utime</i>, and <i>si_stime</i>, providing information about the child. The <i>si_pid</i> field is the process ID of the child; <i>si_uid</i> is the child's real user ID. The <i>si_status</i> field contains the exit status of the child (if <i>si_code</i> is <b>CLD_EXITED</b>), or the signal number that caused the process to change state. The <i>si_utime</i> and <i>si_stime</i> contain the user and system CPU time used by the child process; these fields do not include the times used by waited-for children (unlike <b><a href="/docs/linux/man/2-getrusage/">getrusage</a></b>(2) and <b><a href="/docs/linux/man/2-times/">times</a></b>(2)). Up to Linux 2.6, and since Linux 2.6.27, these fields report CPU time in units of <i>sysconf(_SC_CLK_TCK)</i>. In Linux 2.6 kernels before Linux 2.6.27, a bug meant that these fields reported time in units of the (configurable) system jiffy (see <b><a href="/docs/linux/man/7-time/">time</a></b>(7)).</dd> 
<dt>•</dt> 
<dd><b>SIGILL</b>, <b>SIGFPE</b>, <b>SIGSEGV</b>, <b>SIGBUS</b>, and <b>SIGTRAP</b> fill in <i>si_addr</i> with the address of the fault. On some architectures, these signals also fill in the <i>si_trapno</i> field.</dd> 
 
<dd>Some suberrors of <b>SIGBUS</b>, in particular <b>BUS_MCEERR_AO</b> and <b>BUS_MCEERR_AR</b>, also fill in <i>si_addr_lsb</i>. This field indicates the least significant bit of the reported address and therefore the extent of the corruption. For example, if a full page was corrupted, <i>si_addr_lsb</i> contains <i>log2(sysconf(_SC_PAGESIZE))</i>. When <b>SIGTRAP</b> is delivered in response to a <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2) event (PTRACE_EVENT_foo), <i>si_addr</i> is not populated, but <i>si_pid</i> and <i>si_uid</i> are populated with the respective process ID and user ID responsible for delivering the trap. In the case of <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2), the tracee will be shown as delivering the event. <b>BUS_MCEERR_*</b> and <i>si_addr_lsb</i> are Linux-specific extensions.</dd> 
 
<dd>The <b>SEGV_BNDERR</b> suberror of <b>SIGSEGV</b> populates <i>si_lower</i> and <i>si_upper</i>.</dd> 
 
<dd>The <b>SEGV_PKUERR</b> suberror of <b>SIGSEGV</b> populates <i>si_pkey</i>.</dd> 
<dt>•</dt> 
<dd><b>SIGIO</b>/<b>SIGPOLL</b> (the two names are synonyms on Linux) fills in <i>si_band</i> and <i>si_fd</i>. The <i>si_band</i> event is a bit mask containing the same values as are filled in the <i>revents</i> field by <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2). The <i>si_fd</i> field indicates the file descriptor for which the I/O event occurred; for further details, see the description of <b>F_SETSIG</b> in <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</dd> 
<dt>•</dt> 
<dd><b>SIGSYS</b>, generated (since Linux 3.5) when a seccomp filter returns <b>SECCOMP_RET_TRAP</b>, fills in <i>si_call_addr</i>, <i>si_syscall</i>, <i>si_arch</i>, <i>si_errno</i>, and other fields as described in <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2).</dd>
</dl> <h3>The si_code field</h3>
<p>The <i>si_code</i> field inside the <i>siginfo_t</i> argument that is passed to a <b>SA_SIGINFO</b> signal handler is a value (not a bit mask) indicating why this signal was sent. For a <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2) event, <i>si_code</i> will contain <b>SIGTRAP</b> and have the ptrace event in the high byte:</p>

<pre>(SIGTRAP | PTRACE_EVENT_foo &lt;&lt; 8).
</pre><p>For a non-<b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2) event, the values that can appear in <i>si_code</i> are described in the remainder of this section. Since glibc 2.20, the definitions of most of these symbols are obtained from <i>&lt;signal.h&gt;</i> by defining feature test macros (before including <i>any</i> header file) as follows:</p>
<dl> 
<dt>•</dt> 
<dd><b>_XOPEN_SOURCE</b> with the value 500 or greater;</dd> 
<dt>•</dt> 
<dd><b>_XOPEN_SOURCE</b> and <b>_XOPEN_SOURCE_EXTENDED</b>; or</dd> 
<dt>•</dt> 
<dd><b>_POSIX_C_SOURCE</b> with the value 200809L or greater.</dd>
</dl>
<p>For the <b>TRAP_*</b> constants, the symbol definitions are provided only in the first two cases. Before glibc 2.20, no feature test macros were required to obtain these symbols.</p>
<p>For a regular signal, the following list shows the values which can be placed in <i>si_code</i> for any signal, along with the reason that the signal was generated.</p> <dl> 
<dt><b>SI_USER</b></dt> 
<dd><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2).</dd> 
<dt><b>SI_KERNEL</b></dt> 
<dd>Sent by the kernel.</dd> 
<dt><b>SI_QUEUE</b></dt> 
<dd><b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3).</dd> 
<dt><b>SI_TIMER</b></dt> 
<dd>POSIX, or <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2) or <b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2) timer expired.</dd> 
<dt><b>SI_MESGQ</b> (since Linux 2.6.6)</dt> 
<dd>POSIX message queue state changed; see <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3).</dd> 
<dt><b>SI_ASYNCIO</b></dt> 
<dd>AIO completed.</dd> 
<dt><b>SI_SIGIO</b></dt> 
<dd>Queued <b>SIGIO</b> (only up to Linux 2.2; from Linux 2.4 onward <b>SIGIO</b>/<b>SIGPOLL</b> fills in <i>si_code</i> as described below).</dd> 
<dt><b>SI_TKILL</b> (since Linux 2.4.19)</dt> 
<dd><b><a href="/docs/linux/man/2-tkill/">tkill</a></b>(2) or <b><a href="/docs/linux/man/2-tgkill/">tgkill</a></b>(2).</dd> 
<dt><b>SI_ASYNCNL</b></dt> 
<dd>Async name lookup completion.</dd>
</dl> <p>The following values can be placed in <i>si_code</i> for a <b>SIGILL</b> signal:</p> <dl> 
<dt><b>ILL_ILLOPC</b></dt> 
<dd>Illegal opcode.</dd> 
<dt><b>ILL_ILLOPN</b></dt> 
<dd>Illegal operand.</dd> 
<dt><b>ILL_ILLADR</b></dt> 
<dd>Illegal addressing mode.</dd> 
<dt><b>ILL_ILLTRP</b></dt> 
<dd>Illegal trap.</dd> 
<dt><b>ILL_PRVOPC</b></dt> 
<dd>Privileged opcode.</dd> 
<dt><b>ILL_PRVREG</b></dt> 
<dd>Privileged register.</dd> 
<dt><b>ILL_COPROC</b></dt> 
<dd>Coprocessor error.</dd> 
<dt><b>ILL_BADSTK</b></dt> 
<dd>Internal stack error.</dd>
</dl> <p>The following values can be placed in <i>si_code</i> for a <b>SIGFPE</b> signal:</p> <dl> 
<dt><b>FPE_INTDIV</b></dt> 
<dd>Integer divide by zero.</dd> 
<dt><b>FPE_INTOVF</b></dt> 
<dd>Integer overflow.</dd> 
<dt><b>FPE_FLTDIV</b></dt> 
<dd>Floating-point divide by zero.</dd> 
<dt><b>FPE_FLTOVF</b></dt> 
<dd>Floating-point overflow.</dd> 
<dt><b>FPE_FLTUND</b></dt> 
<dd>Floating-point underflow.</dd> 
<dt><b>FPE_FLTRES</b></dt> 
<dd>Floating-point inexact result.</dd> 
<dt><b>FPE_FLTINV</b></dt> 
<dd>Floating-point invalid operation.</dd> 
<dt><b>FPE_FLTSUB</b></dt> 
<dd>Subscript out of range.</dd> 
<dt><b>FPE_FLTUNK</b> (since Linux 4.17)</dt> 
<dd>Undiagnosed floating-point exception.</dd> 
<dt><b>FPE_CONDTRAP</b> (PARISC only)</dt> 
<dd>Trap on condition.</dd>
</dl> <p>The following values can be placed in <i>si_code</i> for a <b>SIGSEGV</b> signal:</p> <dl> 
<dt><b>SEGV_MAPERR</b></dt> 
<dd>Address not mapped to object.</dd> 
<dt><b>SEGV_ACCERR</b></dt> 
<dd>Invalid permissions for mapped object.</dd> 
<dt><b>SEGV_BNDERR</b> (since Linux 3.19)</dt> 
<dd>Failed address bound checks.</dd> 
<dt><b>SEGV_PKUERR</b> (since Linux 4.6)</dt> 
<dd>Access was denied by memory protection keys. See <b><a href="/docs/linux/man/7-pkeys/">pkeys</a></b>(7). The protection key which applied to this access is available via <i>si_pkey</i>.</dd> 
<dt><b>SEGV_ACCADI</b> (since Linux 4.17; SPARC only)</dt> 
<dd>Application Data Integrity not enabled for mapped object.</dd> 
<dt><b>SEGV_ADIDERR</b> (since Linux 4.17; SPARC only)</dt> 
<dd>Disrupting Memory Corruption Detection error.</dd> 
<dt><b>SEGV_ADIPERR</b> (since Linux 4.17; SPARC only)</dt> 
<dd>Precise Memory Corruption Detection exception.</dd> 
<dt><b>SEGV_MTEAERR</b> (since Linux 5.10; ARM only)</dt> 
<dd>Asynchronous Memory Tagging Extension error.</dd> 
<dt><b>SEGV_MTESERR</b> (since Linux 5.10; ARM only)</dt> 
<dd>Synchronous Memory Tagging Extension exception.</dd> 
<dt><b>SEGV_CPERR</b> (since Linux 6.10)</dt> 
<dd>Control protection fault.</dd>
</dl> <p>The following values can be placed in <i>si_code</i> for a <b>SIGBUS</b> signal:</p> <dl> 
<dt><b>BUS_ADRALN</b></dt> 
<dd>Invalid address alignment.</dd> 
<dt><b>BUS_ADRERR</b></dt> 
<dd>Nonexistent physical address.</dd> 
<dt><b>BUS_OBJERR</b></dt> 
<dd>Object-specific hardware error.</dd> 
<dt><b>BUS_MCEERR_AR</b> (since Linux 2.6.32)</dt> 
<dd>Hardware memory error consumed on a machine check; action required.</dd> 
<dt><b>BUS_MCEERR_AO</b> (since Linux 2.6.32)</dt> 
<dd>Hardware memory error detected in process but not consumed; action optional.</dd>
</dl> <p>The following values can be placed in <i>si_code</i> for a <b>SIGTRAP</b> signal:</p> <dl> 
<dt><b>TRAP_BRKPT</b></dt> 
<dd>Process breakpoint.</dd> 
<dt><b>TRAP_TRACE</b></dt> 
<dd>Process trace trap.</dd> 
<dt><b>TRAP_BRANCH</b> (since Linux 2.4; IA64 only)</dt> 
<dd>Process taken branch trap.</dd> 
<dt><b>TRAP_HWBKPT</b> (since Linux 2.4; IA64 only)</dt> 
<dd>Hardware breakpoint/watchpoint.</dd> 
<dt><b>TRAP_UNK</b> (since Linux 4.18)</dt> 
<dd>Undiagnosed trap.</dd> 
<dt><b>TRAP_PERF</b> (since Linux 5.13 and glibc 2.43)</dt> 
<dd>Perf event with sigtrap=1.</dd>
</dl> <p>The following values can be placed in <i>si_code</i> for a <b>SIGCHLD</b> signal:</p> <dl> 
<dt><b>CLD_EXITED</b></dt> 
<dd>Child has exited.</dd> 
<dt><b>CLD_KILLED</b></dt> 
<dd>Child was killed.</dd> 
<dt><b>CLD_DUMPED</b></dt> 
<dd>Child terminated abnormally.</dd> 
<dt><b>CLD_TRAPPED</b></dt> 
<dd>Traced child has trapped.</dd> 
<dt><b>CLD_STOPPED</b></dt> 
<dd>Child has stopped.</dd> 
<dt><b>CLD_CONTINUED</b> (since Linux 2.6.9)</dt> 
<dd>Stopped child has continued.</dd>
</dl> <p>The following values can be placed in <i>si_code</i> for a <b>SIGIO</b>/<b>SIGPOLL</b> signal:</p> <dl> 
<dt><b>POLL_IN</b></dt> 
<dd>Data input available.</dd> 
<dt><b>POLL_OUT</b></dt> 
<dd>Output buffers available.</dd> 
<dt><b>POLL_MSG</b></dt> 
<dd>Input message available.</dd> 
<dt><b>POLL_ERR</b></dt> 
<dd>I/O error.</dd> 
<dt><b>POLL_PRI</b></dt> 
<dd>High priority input available.</dd> 
<dt><b>POLL_HUP</b></dt> 
<dd>Device disconnected.</dd>
</dl> <p>The following values can be placed in <i>si_code</i> for a <b>SIGSYS</b> signal:</p> <dl> 
<dt><b>SYS_SECCOMP</b> (since Linux 3.5 and glibc 2.43)</dt> 
<dd>Triggered by a <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2) filter rule.</dd> 
<dt><b>SYS_USER_DISPATCH</b> (since Linux 5.11 and glibc 2.43)</dt> 
<dd>Syscall user dispatch triggered.</dd>
</dl> <p>The following value can be placed in <i>si_code</i> for a <b>SIGEMT</b> signal:</p> <dl> 
<dt><b>EMT_TAGOVF</b> (SPARC only)</dt> 
<dd>Tag overflow.</dd>
</dl> <h3>Dynamically probing for flag bit support</h3>
<p>The <b>sigaction</b>() call on Linux accepts unknown bits set in <i>act-&gt;sa_flags</i> without error. The behavior of the kernel starting with Linux 5.11 is that a second <b>sigaction</b>() will clear unknown bits from <i>oldact-&gt;sa_flags</i>. However, historically, a second <b>sigaction</b>() call would typically leave those bits set in <i>oldact-&gt;sa_flags</i>.</p>
<p>This means that support for new flags cannot be detected simply by testing for a flag in <i>sa_flags</i>, and a program must test that <b>SA_UNSUPPORTED</b> has been cleared before relying on the contents of <i>sa_flags</i>.</p>
<p>Since the behavior of the signal handler cannot be guaranteed unless the check passes, it is wise to either block the affected signal while registering the handler and performing the check in this case, or where this is not possible, for example if the signal is synchronous, to issue the second <b>sigaction</b>() in the signal handler itself.</p>
<p>In kernels that do not support a specific flag, the kernel's behavior is as if the flag was not set, even if the flag was set in <i>act-&gt;sa_flags</i>.</p>
<p>The flags <b>SA_NOCLDSTOP</b>, <b>SA_NOCLDWAIT</b>, <b>SA_SIGINFO</b>, <b>SA_ONSTACK</b>, <b>SA_RESTART</b>, <b>SA_NODEFER</b>, <b>SA_RESETHAND</b>, and, if defined by the architecture, <b>SA_RESTORER</b> may not be reliably probed for using this mechanism, because they were introduced before Linux 5.11. However, in general, programs may assume that these flags are supported, since they have all been supported since Linux 2.6, which was released in the year 2003.</p>
<p>See EXAMPLES below for a demonstration of the use of <b>SA_UNSUPPORTED</b>.</p> <h2>RETURN VALUE</h2>
<p><b>sigaction</b>() returns 0 on success; on error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>act</i> or <i>oldact</i> points to memory which is not a valid part of the process address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid signal was specified. This will also be generated if an attempt is made to change the action for <b>SIGKILL</b> or <b>SIGSTOP</b>, which cannot be caught or ignored.</dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>The glibc wrapper function for <b>sigaction</b>() gives an error (<b>EINVAL</b>) on attempts to change the disposition of the two real-time signals used internally by the NPTL threading implementation. See <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7) for details.</p>
<p>On architectures where the signal trampoline resides in the C library, the glibc wrapper function for <b>sigaction</b>() places the address of the trampoline code in the <i>act.sa_restorer</i> field and sets the <b>SA_RESTORER</b> flag in the <i>act.sa_flags</i> field. See <b><a href="/docs/linux/man/2-sigreturn/">sigreturn</a></b>(2).</p>
<p>The original Linux system call was named <b>sigaction</b>(). However, with the addition of real-time signals in Linux 2.2, the fixed-size, 32-bit <i>sigset_t</i> type supported by that system call was no longer fit for purpose. Consequently, a new system call, <b>rt_sigaction</b>(), was added to support an enlarged <i>sigset_t</i> type. The new system call takes a fourth argument, <i>size_t sigsetsize</i>, which specifies the size in bytes of the signal sets in <i>act.sa_mask</i> and <i>oldact.sa_mask</i>. This argument is currently required to have the value <i>sizeof(sigset_t)</i> (or the error <b>EINVAL</b> results). The glibc <b>sigaction</b>() wrapper function hides these details from us, transparently calling <b>rt_sigaction</b>() when the kernel provides it.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4.</p>
<p>POSIX.1-1990 disallowed setting the action for <b>SIGCHLD</b> to <b>SIG_IGN</b>. POSIX.1-2001 and later allow this possibility, so that ignoring <b>SIGCHLD</b> can be used to prevent the creation of zombies (see <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2)). Nevertheless, the historical BSD and System V behaviors for ignoring <b>SIGCHLD</b> differ, so that the only completely portable method of ensuring that terminated children do not become zombies is to catch the <b>SIGCHLD</b> signal and perform a <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2) or similar.</p>
<p>POSIX.1-1990 specified only <b>SA_NOCLDSTOP</b>. POSIX.1-2001 added <b>SA_NOCLDWAIT</b>, <b>SA_NODEFER</b>, <b>SA_ONSTACK</b>, <b>SA_RESETHAND</b>, <b>SA_RESTART</b>, and <b>SA_SIGINFO</b> as XSI extensions. POSIX.1-2008 moved <b>SA_NODEFER</b>, <b>SA_RESETHAND</b>, <b>SA_RESTART</b>, and <b>SA_SIGINFO</b> to the base specifications. Use of these latter values in <i>sa_flags</i> may be less portable in applications intended for older UNIX implementations.</p>
<p>The <b>SA_RESETHAND</b> flag is compatible with the SVr4 flag of the same name.</p>
<p>The <b>SA_NODEFER</b> flag is compatible with the SVr4 flag of the same name under kernels 1.3.9 and later. On older kernels the Linux implementation allowed the receipt of any signal, not just the one we are installing (effectively overriding any <i>sa_mask</i> settings).</p> <h2>NOTES</h2>
<p>A child created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) inherits a copy of its parent's signal dispositions. During an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), the dispositions of handled signals are reset to the default; the dispositions of ignored signals are left unchanged.</p>
<p>According to POSIX, the behavior of a process is undefined after it ignores a <b>SIGFPE</b>, <b>SIGILL</b>, or <b>SIGSEGV</b> signal that was not generated by <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2) or <b><a href="/docs/linux/man/3-raise/">raise</a></b>(3). Integer division by zero has undefined result. On some architectures it will generate a <b>SIGFPE</b> signal. (Also dividing the most negative integer by -1 may generate <b>SIGFPE</b>.) Ignoring this signal might lead to an endless loop.</p>
<p><b>sigaction</b>() can be called with a NULL second argument to query the current signal handler. It can also be used to check whether a given signal is valid for the current machine by calling it with NULL second and third arguments.</p>
<p>It is not possible to block <b>SIGKILL</b> or <b>SIGSTOP</b> (by specifying them in <i>sa_mask</i>). Attempts to do so are silently ignored.</p>
<p>See <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3) for details on manipulating signal sets.</p>
<p>See <b><a href="/docs/linux/man/7-signal-safety/">signal-safety</a></b>(7) for a list of the async-signal-safe functions that can be safely called inside from inside a signal handler.</p>
<p>POSIX only guarantees <b>SI_TIMER</b> for signals created by <i><a href="/docs/linux/man/2-timer_create/">timer_create</a></i>(2). Implementations are free to also provide it for other types of timers. The Linux behavior matches NetBSD.</p> <h3>Undocumented</h3>
<p>Before the introduction of <b>SA_SIGINFO</b>, it was also possible to get some additional information about the signal. This was done by providing an <i>sa_handler</i> signal handler with a second argument of type <i>struct sigcontext</i>, which is the same structure as the one that is passed in the <i>uc_mcontext</i> field of the <i>ucontext</i> structure that is passed (via a pointer) in the third argument of the <i>sa_sigaction</i> handler. See the relevant Linux kernel sources for details. This use is obsolete now.</p> <h2>BUGS</h2>
<p>When delivering a signal resulting from a hardware exception with a <b>SA_SIGINFO</b> handler, the kernel does not always provide meaningful values for all of the fields of the <i>siginfo_t</i> that are relevant for that signal. For example, when the x86 <i>int</i> instruction is called with a forbidden argument (any number other than 3 or 128), a <b>SIGSEGV</b> signal is delivered, but the <i>siginfo_t</i> passed to the signal handler has all its fields besides <i>si_signo</i> and <i>si_code</i> set to zero, even if other fields should be set (as an example, <i>si_addr</i> should be non-zero for all <b>SIGSEGV</b> signals).</p>
<p>Up to and including Linux 2.6.13, specifying <b>SA_NODEFER</b> in <i>sa_flags</i> prevents not only the delivered signal from being masked during execution of the handler, but also the signals specified in <i>sa_mask</i>. This bug was fixed in Linux 2.6.14.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-mprotect/">mprotect</a></b>(2).</p> <h3>Probing for flag support</h3>
<p>The following example program exits with status <b>EXIT_SUCCESS</b> if <b>SA_EXPOSE_TAGBITS</b> is determined to be supported, and <b>EXIT_FAILURE</b> otherwise.</p>

<pre>#include &lt;signal.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
static void
handler(int signo, siginfo_t *info, void *context)
{
    struct sigaction oldact;
    if (sigaction(SIGSEGV, NULL, &amp;oldact) == -1
        || (oldact.sa_flags &amp; SA_UNSUPPORTED)
        || !(oldact.sa_flags &amp; SA_EXPOSE_TAGBITS))
    {
        _exit(EXIT_FAILURE);
    }
    _exit(EXIT_SUCCESS);
}
int
main(void)
{
    struct sigaction act = { 0 };
    act.sa_flags = SA_SIGINFO | SA_UNSUPPORTED | SA_EXPOSE_TAGBITS;
    act.sa_sigaction = &amp;handler;
    if (sigaction(SIGSEGV, &amp;act, NULL) == -1) {
        perror(&quot;sigaction&quot;);
        exit(EXIT_FAILURE);
    }
    raise(SIGSEGV);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-pause/">pause</a></b>(2), <b><a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a></b>(2), <b><a href="/docs/linux/man/2-restart_syscall/">restart_syscall</a></b>(2), <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2), <b><a href="/docs/linux/man/2-sigaltstack/">sigaltstack</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-signalfd/">signalfd</a></b>(2), <b><a href="/docs/linux/man/2-sigpending/">sigpending</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/2-sigreturn/">sigreturn</a></b>(2), <b><a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a></b>(2), <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2), <b><a href="/docs/linux/man/3-killpg/">killpg</a></b>(3), <b><a href="/docs/linux/man/3-raise/">raise</a></b>(3), <b><a href="/docs/linux/man/3-siginterrupt/">siginterrupt</a></b>(3), <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3), <b><a href="/docs/linux/man/3-sigsetops/">sigsetops</a></b>(3), <b><a href="/docs/linux/man/3-sigvec/">sigvec</a></b>(3), <b><a href="/docs/linux/man/5-core/">core</a></b>(5), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
