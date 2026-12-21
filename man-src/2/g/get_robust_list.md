---

title: "get_robust_list(2)"
name: "get_robust_list"
section: "2"
letter: "g"
url: "/docs/linux/man/2-get_robust_list/"
description: "get_robust_list, set_robust_list – get/set list of robust futexes"
---

<p>get_robust_list, set_robust_list – get/set list of robust futexes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;   /* Definition of struct robust_list_head */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_get_robust_list, int pid,
             struct robust_list_head **head_ptr, size_t *sizep);
long syscall(SYS_set_robust_list,
             struct robust_list_head *head, size_t size);</code></pre><p>Note: glibc provides no wrappers for these system calls, necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>These system calls deal with per-thread robust futex lists. These lists are managed in user space: the kernel knows only about the location of the head of the list. A thread can inform the kernel of the location of its robust futex list using <b>set_robust_list</b>(). The address of a thread's robust futex list can be obtained using <b>get_robust_list</b>().</p>
<p>The purpose of the robust futex list is to ensure that if a thread accidentally fails to unlock a futex before terminating or calling <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), another thread that is waiting on that futex is notified that the former owner of the futex has died. This notification consists of two pieces: the <b>FUTEX_OWNER_DIED</b> bit is set in the futex word, and the kernel performs a <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2) <b>FUTEX_WAKE</b> operation on one of the threads waiting on the futex.</p>
<p>The <b>get_robust_list</b>() system call returns the head of the robust futex list of the thread whose thread ID is specified in <i>pid</i>. If <i>pid</i> is 0, the head of the list for the calling thread is returned. The list head is stored in the location pointed to by <i>head_ptr</i>. The size of the object pointed to by <i>**head_ptr</i> is stored in <i>sizep</i>.</p>
<p>Permission to employ <b>get_robust_list</b>() is governed by a ptrace access mode <b>PTRACE_MODE_READ_REALCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</p>
<p>The <b>set_robust_list</b>() system call requests the kernel to record the head of the list of robust futexes owned by the calling thread. The <i>head</i> argument is the list head to record. The <i>size</i> argument should be <i>sizeof(*head)</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>set_robust_list</b>() and <b>get_robust_list</b>() system calls return zero when the operation is successful, an error code otherwise.</p> <h2>ERRORS</h2>
<p>The <b>set_robust_list</b>() system call can fail with the following error:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>size</i> does not equal <i>sizeof(struct robust_list_head)</i>.</dd>
</dl>
<p>The <b>get_robust_list</b>() system call can fail with the following errors:</p>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>The head of the robust futex list can't be stored at the location <i>head</i>.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process does not have permission to see the robust futex list of the thread with the thread ID <i>pid</i>, and does not have the <b>CAP_SYS_PTRACE</b> capability.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No thread with the thread ID <i>pid</i> could be found.</dd>
</dl> <h2>VERSIONS</h2>
<p>These system calls were added in Linux 2.6.17.</p> <h2>NOTES</h2>
<p>These system calls are not needed by normal applications.</p>
<p>A thread can have only one robust futex list; therefore applications that wish to use this functionality should use the robust mutexes provided by glibc.</p>
<p>In the initial implementation, a thread waiting on a futex was notified that the owner had died only if the owner terminated. Starting with Linux 2.6.28, notification was extended to include the case where the owner performs an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>The thread IDs mentioned in the main text are <i>kernel</i> thread IDs of the kind returned by <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) and <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-futex/">futex</a></b>(2), <b><a href="/docs/linux/man/3-pthread_mutexattr_setrobust/">pthread_mutexattr_setrobust</a></b>(3)</p>
<p><i>Documentation/robust-futexes.rst</i> and <i>Documentation/robust-futex-ABI.rst</i> in the Linux kernel source tree</p>
