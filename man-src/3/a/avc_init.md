---

title: "avc_init(3)"
name: "avc_init"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avc_init/"
description: "avc_init – legacy userspace SELinux AVC setup"
---

<p>avc_init – legacy userspace SELinux AVC setup</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
#include &lt;selinux/avc.h&gt;
int avc_init(const char *msgprefix,
const struct avc_memory_callback *mem_callbacks,
const struct avc_log_callback *log_callbacks,
const struct avc_thread_callback *thread_callbacks,
const struct avc_lock_callback *lock_callbacks);</code></pre><h2>DESCRIPTION</h2>
<p><b>avc_init</b>() is deprecated; please use <b><a href="/docs/linux/man/3-avc_open/">avc_open</a></b>(3) in conjunction with <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3) in all new code.</p>
<p><b>avc_init</b>() initializes the userspace AVC and must be called before any other AVC operation can be performed. A non-NULL <i>msgprefix</i> will be prepended to all audit messages produced by the userspace AVC. The default is `uavc'. The remaining arguments, if non-NULL, specify callbacks to be used by the userspace AVC.</p> <h2>CALLBACKS</h2>
<p>The userspace AVC can be directed how to perform memory allocation, logging, thread creation, and locking via callback functions passed to <b>avc_init</b>(). The purpose of this functionality is to allow the userspace AVC to be smoothly integrated into existing userspace object managers.</p>
<p>Use an <b>avc_memory_callback</b> structure to specify alternate functions for dynamic memory allocation.</p>
 <pre>struct avc_memory_callback {
	void	*(*func_malloc)(size_t size);
	void	(*func_free)(void *ptr);
};</pre> <p>The two fields of the structure should be pointers to functions which behave as <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) and <b><a href="/docs/linux/man/3-free/">free</a></b>(3), which are used by default.</p>
<p>Use an <b>avc_log_callback</b> structure to specify alternate functions for logging.</p>
 <pre>struct avc_log_callback {
	void	(*func_log)(const char *fmt, ...);
	void	(*func_audit)(void *auditdata,
			security_class_t class,
			char *msgbuf, size_t msgbufsize);
};</pre> <p>The <b>func_log</b> callback should accept a <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) style format and arguments and log them as desired. The default behavior prints the message on the standard error. The <b>func_audit</b> callback should interpret the <i>auditdata</i> parameter for the given <i>class</i>, printing a human-readable interpretation to <i>msgbuf</i> using no more than <i>msgbufsize</i> characters. The default behavior is to ignore <i>auditdata</i>.</p>
<p>Use an <b>avc_thread_callback</b> structure to specify functions for starting and manipulating threads.</p>
 <pre>struct avc_thread_callback {
	void	*(*func_create_thread)(void (*run)(void));
	void	(*func_stop_thread)(void *thread);
};</pre> <p>The <b>func_create_thread</b> callback should create a new thread and return a pointer which references it. The thread should execute the <i>run</i> argument, which does not return under normal conditions. The <b>func_stop_thread</b> callback should cancel the running thread referenced by <i>thread</i>. By default, threading is not used; see <b>KERNEL STATUS PAGE</b> and <b>NETLINK NOTIFICATION</b> below.</p>
<p>Use an <b>avc_lock_callback</b> structure to specify functions to create, obtain, and release locks for use by threads.</p>
 <pre>struct avc_lock_callback {
	void	*(*func_alloc_lock)(void);
	void	(*func_get_lock)(void *lock);
	void	(*func_release_lock)(void *lock);
	void	(*func_free_lock)(void *lock);
};</pre> <p>The <b>func_alloc_lock</b> callback should create a new lock, returning a pointer which references it. The <b>func_get_lock</b> callback should obtain <i>lock</i>, blocking if necessary. The <b>func_release_lock</b> callback should release <i>lock</i>. The <b>func_free_lock</b> callback should destroy <i>lock</i>, freeing any resources associated with it. The default behavior is not to perform any locking. Note that undefined behavior may result if threading is used without appropriate locking.</p> <h2>KERNEL STATUS PAGE</h2>
<p>Linux kernel version 2.6.37 supports the SELinux kernel status page, enabling userspace applications to <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) SELinux status state in read-only mode to avoid system calls during the cache hit code path.</p>
<p><b>avc_init</b>() calls <b><a href="/docs/linux/man/3-selinux_status_open/">selinux_status_open</a></b>(3) to initialize the selinux status state. If successfully initialized, the userspace AVC will default to single-threaded mode and ignore the <b>func_create_thread</b> and <b>func_stop_thread</b> callbacks. All callbacks set via <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3) will still be honored.</p>
<p><b><a href="/docs/linux/man/3-avc_has_perm/">avc_has_perm</a></b>(3) and <b><a href="/docs/linux/man/3-selinux_check_access/">selinux_check_access</a></b>(3) both check for status updates through calls to <b><a href="/docs/linux/man/3-selinux_status_updated/">selinux_status_updated</a></b>(3) at the start of each permission query and take the appropriate action.</p>
<p>Two status types are currently implemented. <b>setenforce</b> events will change the effective enforcing state used within the AVC, and <b>policyload</b> events will result in a cache flush.</p> <h2>NETLINK NOTIFICATION</h2>
<p>In the event that the kernel status page is not successfully <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)'ed the AVC will default to the netlink fallback mechanism, which opens a netlink socket for receiving status updates. <b>setenforce</b> and <b>policyload</b> events will have the same results as for the status page implementation, but all status update checks will now require a system call.</p>
<p>By default, <b><a href="/docs/linux/man/3-avc_open/">avc_open</a></b>(3) does not set threading or locking callbacks. In the fallback case, the userspace AVC checks for new netlink messages at the start of each permission query. If threading and locking callbacks are passed to <b>avc_init</b>(), a dedicated thread will be started to listen on the netlink socket. This may increase performance in the absence of the status page and will ensure that log messages are generated immediately rather than at the time of the next permission query.</p> <h2>RETURN VALUE</h2>
<p>Functions with a return value return zero on success. On error, -1 is returned and <i>errno</i> is set appropriately.</p> <h2>NOTES</h2>
<p>The <i>msgprefix</i> argument to <b>avc_init</b>() currently has a length limit of 15 characters and will be truncated if necessary.</p>
<p>If a provided <b>func_malloc</b> callback does not set <i>errno</i> appropriately on error, userspace AVC calls may exhibit the same behavior.</p>
<p>If a netlink thread has been created and an error occurs on the socket (such as an access error), the thread may terminate and cause the userspace AVC to return <b>EINVAL</b> on all further permission checks until <b>avc_destroy</b> is called.</p> <h2>AUTHOR</h2>
<p>Eamon Walsh &lt;ewalsh@tycho.nsa.gov&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-avc_open/">avc_open</a></b>(3), <b><a href="/docs/linux/man/3-selinux_status_open/">selinux_status_open</a></b>(3), <b><a href="/docs/linux/man/3-selinux_status_updated/">selinux_status_updated</a></b>(3), <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
