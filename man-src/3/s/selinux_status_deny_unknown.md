---
title: "selinux_status_deny_unknown(3)"
name: "selinux_status_deny_unknown"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_status_deny_unknown/"
description: "selinux_status_open, selinux_status_close, selinux_status_updated, selinux_status_getenforce, selinux_status_policyload and selinux_status_deny_unknown – reference the SELinux kernel status without invocation of system calls"
---

<p>selinux_status_open, selinux_status_close, selinux_status_updated, selinux_status_getenforce, selinux_status_policyload and selinux_status_deny_unknown – reference the SELinux kernel status without invocation of system calls</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/avc.h&gt;
int selinux_status_open(int fallback);
void selinux_status_close(void);
int selinux_status_updated(void);
int selinux_status_getenforce(void);
int selinux_status_policyload(void);
int selinux_status_deny_unknown(void);</code></pre><h2>DESCRIPTION</h2>
<p>Linux 2.6.37 or later provides a SELinux kernel status page; being mostly placed on <i>/sys/fs/selinux/status</i> entry. It enables userspace applications to mmap this page with read-only mode, then it informs some status without system call invocations.</p>
<p>In some cases that a userspace application tries to apply heavy frequent access control; such as row-level security in databases, it will face unignorable cost to communicate with kernel space to check invalidation of userspace avc.</p>
<p>These functions provides applications a way to know some kernel events without system-call invocation or worker thread for monitoring.</p>
<p><b>selinux_status_open</b>() tries to <b><a href="/docs/linux/man/2-open/">open</a></b>(2) <i>/sys/fs/selinux/status</i> and <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) it in read-only mode. The file-descriptor and pointer to the page shall be stored internally; Don't touch them directly. Set 1 on the <i>fallback</i> argument to handle a case of older kernels without kernel status page support. In this case, this function tries to open a netlink socket using <b><a href="/docs/linux/man/3-avc_netlink_open/">avc_netlink_open</a></b>(3) and overwrite corresponding callbacks (setenforce and policyload). Thus, we need to pay attention to the interaction with these interfaces, when fallback mode is enabled.</p>
<p><b>selinux_status_close</b>() unmap the kernel status page and close its file descriptor, or close the netlink socket if fallbacked.</p>
<p><b>selinux_status_updated</b>() processes status update events. There are two kinds of status updates. <b>setenforce</b> events will change the effective enforcing state used within the AVC, and <b>policyload</b> events will result in a cache flush.</p>
<p>This function returns 0 if there have been no updates since the last call, 1 if there have been updates since the last call, or -1 on error.</p>
<p><b>selinux_status_getenforce</b>() returns 0 if SELinux is running in permissive mode, 1 if enforcing mode, or -1 on error. Same as <b><a href="/docs/linux/man/3-security_getenforce/">security_getenforce</a></b>(3) except with or without system call invocation.</p>
<p><b>selinux_status_policyload</b>() returns times of policy reloaded on the running system, or -1 on error. Note that it is not a reliable value on fallback-mode until it receive the first event message via netlink socket. Thus, don't use this value to know actual times of policy reloaded.</p>
<p><b>selinux_status_deny_unknown</b>() returns 0 if SELinux treats policy queries on undefined object classes or permissions as being allowed, 1 if such queries are denied, or -1 on error.</p> <h2>RETURN VALUE</h2>
<p><b>selinux_status_open</b>() returns 0 or 1 on success. 1 means we are ready to use these interfaces, but netlink socket was opened as fallback instead of the kernel status page. On error, -1 shall be returned.</p>
<p>Any other functions with a return value shall return its characteristic value as described above, or -1 on errors.</p> <h2>CAVEATS</h2>
<p>These functions are not thread-safe, you have to protect them from concurrent calls using exclusive locks when multiple threads are executing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/3-avc_netlink_open/">avc_netlink_open</a></b>(3), <b><a href="/docs/linux/man/3-security_getenforce/">security_getenforce</a></b>(3), <b><a href="/docs/linux/man/3-security_deny_unknown/">security_deny_unknown</a></b>(3)</p>
