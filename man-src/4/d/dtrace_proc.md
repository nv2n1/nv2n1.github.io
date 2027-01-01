---
title: "dtrace_proc(4)"
name: "dtrace_proc"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dtrace_proc/"
description: "dtrace_proc – a DTrace provider for tracing events related to user processes"
---

<p><code>dtrace_proc</code> – a DTrace provider for tracing events related to user processes</p> <h2>SYNOPSIS</h2>
<pre><code>proc:::create(struct proc *, struct proc *, int);
proc:::exec(char *);
proc:::exec-failure(int);
proc:::exec-success(char *);
proc:::exit(int);
proc:::signal-clear(int, ksiginfo_t *);
proc:::signal-discard(struct thread *, struct proc *, int);
proc:::signal-send(struct thread *, struct proc *, int);</code></pre><h2>DESCRIPTION</h2>
<p>The DTrace <code>proc</code> provider provides insight into events related to user processes: process and thread creation and termination events, and process signalling.</p>
<p>The <code>proc:::create</code>() probe fires when a user process is created via the <a href="/docs/linux/man/2-fork/">fork</a>(2), <a href="/docs/linux/man/2-vfork/">vfork</a>(2), <a href="/docs/linux/man/2-pdfork/">pdfork</a>(2), or <a href="/docs/linux/man/2-rfork/">rfork</a>(2) system calls. In particular, kernel processes created with the kproc(9) KPI will not trigger this probe. The <code>proc:::create</code>() probe's first two arguments are the new child process and its parent, respectively. The third argument is a mask of <a href="/docs/linux/man/2-rfork/">rfork</a>(2) flags indicating which process resources are to be shared between the parent and child processes.</p>
<p>The <code>proc:::exec</code>() probe fires when a process attempts to execute a file. Its argument is the specified filename for the file. If the attempt fails because of an error, the <code>proc:::exec-failure</code>() probe will subsequently fire, providing the corresponding <a href="/docs/linux/man/2-errno/">errno</a>(2) value in its first argument. Otherwise, the <code>proc:::exec-success</code>() probe will fire.</p>
<p>The <code>proc:::exit</code>() probe fires when a process exits or is terminated. Its argument is the corresponding <code>SIGCHLD</code> signal code; valid values are documented in the siginfo(3) manual page and defined in signal.h. For example, when a process exits normally, the value of <code>args[0]</code> will be <code>CLD_EXITED</code>.</p>
<p>The <code>proc:::signal-send</code>() probe fires when a signal is about to be sent to a process. The <code>proc:::signal-discard</code>() probe fires when a signal is sent to a process that ignores it. This probe will fire after the <code>proc:::signal-send</code>() probe for the signal in question. The arguments to these probes are the thread and process to which the signal will be sent, and the signal number of the signal. Valid signal numbers are defined in the <a href="/docs/linux/man/3-signal/">signal</a>(3) manual page. The <code>proc:::signal-clear</code>() probe fires when a pending signal has been cleared by one of the <a href="/docs/linux/man/2-sigwait/">sigwait</a>(2), <a href="/docs/linux/man/2-sigtimedwait/">sigtimedwait</a>(2), or <a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a>(2) system calls. Its arguments are the signal number of the cleared signal, and a pointer to the corresponding signal information. The <var>siginfo_t</var> for the signal can be obtained from <code>args[1]-&gt;ksi_info</code>.</p> <h2>ARGUMENTS</h2>
<p>Though the <code>proc</code> provider probes use native FreeBSD arguments types, standard D types for processes and threads are available. These are <var>psinfo_t</var> and <var>lwpsinfo_t</var> respectively, and are defined in /usr/lib/dtrace/psinfo.d. This file also defines two global variables, <var>curpsinfo</var> and <var>curlwpsinfo</var>, which provide representations of the current process and thread using these types.</p>
<p>The fields of <var>psinfo_t</var> are:</p> <dl> 
<dt><var>int pr_nlwp</var></dt> 
<dd>Number of threads in the process.</dd> 
<dt><var>pid_t pr_pid</var></dt> 
<dd>Process ID.</dd> 
<dt><var>pid_t pr_ppid</var></dt> 
<dd>Process ID of the parent process, or 0 if the process does not have a parent.</dd> 
<dt><var>pid_t pr_pgid</var></dt> 
<dd>Process ID of the process group leader.</dd> 
<dt><var>pid_t pr_sid</var></dt> 
<dd>Session ID, or 0 if the process does not belong to a session.</dd> 
<dt><var>pid_t pr_uid</var></dt> 
<dd>Real user ID.</dd> 
<dt><var>pid_t pr_euid</var></dt> 
<dd>Effective user ID.</dd> 
<dt><var>pid_t pr_gid</var></dt> 
<dd>Real group ID.</dd> 
<dt><var>pid_t pr_egid</var></dt> 
<dd>Effective group ID.</dd> 
<dt><var>uintptr_t pr_addr</var></dt> 
<dd>Pointer to the <var>struct proc</var> for the process.</dd> 
<dt><var>string pr_psargs</var></dt> 
<dd>Process arguments.</dd> 
<dt><var>u_int pr_arglen</var></dt> 
<dd>Length of the process argument string.</dd> 
<dt><var>u_int pr_jailid</var></dt> 
<dd>Jail ID of the process.</dd>
</dl> <p>The fields of <var>lwpsinfo_t</var> are:</p> <dl> 
<dt><var>id_t pr_lwpid</var></dt> 
<dd>Thread ID.</dd> 
<dt><var>int pr_flag</var></dt> 
<dd>Thread flags.</dd> 
<dt><var>int pr_pri</var></dt> 
<dd>Real scheduling priority of the thread.</dd> 
<dt><var>char pr_state</var></dt> 
<dd>Currently always 0.</dd> 
<dt><var>char pr_sname</var></dt> 
<dd>Currently always ‘<code></code>’?.</dd> 
<dt><var>short pr_syscall</var></dt> 
<dd>Currently always 0.</dd> 
<dt><var>uintptr_t pr_addr</var></dt> 
<dd>Pointer to the <var>struct thread</var> for the thread.</dd> 
<dt><var>uintptr_t pr_wchan</var></dt> 
<dd>Current wait address on which the thread is sleeping.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/lib/dtrace/psinfo.d</dt> 
<dd>DTrace type and translator definitions for the <code>proc</code> provider.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following script logs process execution events as they occur:</p> <pre>#pragma D option quiet

proc:::exec-success
{
        printf(&quot;%s&quot;, curpsinfo-&gt;pr_psargs);
}</pre> <p>Note that the <code>pr_psargs</code> field is subject to the limit defined by the <var>kern.ps_arg_cache_limit</var> sysctl. In particular, processes with an argument list longer than the value defined by this sysctl cannot be logged in this way.</p> <h2>COMPATIBILITY</h2>
<p>The <code>proc</code> provider in FreeBSD is not compatible with the <code>proc</code> provider in Solaris. In particular, FreeBSD uses the native <var>struct proc</var> and <var>struct thread</var> types for probe arguments rather than translated types. Additionally, a number of <code>proc</code> provider probes found in Solaris are not currently available on FreeBSD.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dtrace/">dtrace</a>(1), <a href="/docs/linux/man/2-errno/">errno</a>(2), <a href="/docs/linux/man/2-fork/">fork</a>(2), <a href="/docs/linux/man/2-pdfork/">pdfork</a>(2), <a href="/docs/linux/man/2-rfork/">rfork</a>(2), <a href="/docs/linux/man/2-vfork/">vfork</a>(2), siginfo(3), <a href="/docs/linux/man/3-signal/">signal</a>(3), dtrace_sched(4), kproc(9)</p> <h2>HISTORY</h2>
<p>The <code>proc</code> provider first appeared in FreeBSD 7.1.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Mark Johnston &lt;<a href="mailto:markj@FreeBSD.org">markj@FreeBSD.org</a>&gt;.</p>
