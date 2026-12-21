---

title: "set_tid_address(2)"
name: "set_tid_address"
section: "2"
letter: "s"
url: "/docs/linux/man/2-set_tid_address/"
description: "set_tid_address – set pointer to thread ID"
---

<p>set_tid_address – set pointer to thread ID</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
pid_t syscall(SYS_set_tid_address, int *tidptr);</code></pre><p>Note: glibc provides no wrapper for set_tid_address(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>For each thread, the kernel maintains two attributes (addresses) called <i>set_child_tid</i> and <i>clear_child_tid</i>. These two attributes contain the value NULL by default.</p>
<dl> 
<dt><i>set_child_tid</i></dt> 
<dd>If a thread is started using <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) with the <b>CLONE_CHILD_SETTID</b> flag, <i>set_child_tid</i> is set to the value passed in the <i>ctid</i> argument of that system call.</dd>
<dd>When <i>set_child_tid</i> is set, the very first thing the new thread does is to write its thread ID at this address.</dd></dl>
<dl> 
<dt><i>clear_child_tid</i></dt> 
<dd>If a thread is started using <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) with the <b>CLONE_CHILD_CLEARTID</b> flag, <i>clear_child_tid</i> is set to the value passed in the <i>ctid</i> argument of that system call.</dd>
</dl>
<p>The system call <b>set_tid_address</b>() sets the <i>clear_child_tid</i> value for the calling thread to <i>tidptr</i>.</p>
<p>When a thread whose <i>clear_child_tid</i> is not NULL terminates, then, if the thread is sharing memory with other threads, then 0 is written at the address specified in <i>clear_child_tid</i> and the kernel performs the following operation:</p>

<pre>futex(clear_child_tid, FUTEX_WAKE, 1, NULL, NULL, 0);
</pre><p>The effect of this operation is to wake a single thread that is performing a futex wait on the memory location. Errors from the futex wake operation are ignored.</p> <h2>RETURN VALUE</h2>
<p><b>set_tid_address</b>() always returns the caller's thread ID.</p> <h2>ERRORS</h2>
<p><b>set_tid_address</b>() always succeeds.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.5.48.</p>
<p>Details as given here are valid since Linux 2.5.49.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2), <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2)</p>
