---

title: "audit_set_pid(3)"
name: "audit_set_pid"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_set_pid/"
description: "audit_set_pid – Set audit daemon process ID"
---

<p>audit_set_pid – Set audit daemon process ID</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_set_pid(int fd, uint32_t pid, rep_wait_t wmode);"</code></pre><h2>DESCRIPTION</h2>
<p>audit_set_pid tells the kernel what the pid is of the audit daemon. The <i>fd</i> argument is an open descriptor to the audit netlink socket. When <i>pid</i> is set to 0, the kernel will log all events to syslog. Otherwise it will try to send events to the netlink connection that has the same <i>pid</i> given by this function. If for some reason the process goes away, the kernel will automatically set the value to 0 itself. Usually this function is called by the audit daemon and not an external program. If <i>wmode</i> is WAIT_YES, the function will wait for an ACK from the kernel.</p>
 <h2>RETURN VALUE</h2>
<p>The return value is &lt;= 0 on error, otherwise it is the netlink sequence id number. This function can have any error that sendto would encounter.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_open/">audit_open</a></b>(3), <b><a href="/docs/linux/man/8-auditd/">auditd</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
