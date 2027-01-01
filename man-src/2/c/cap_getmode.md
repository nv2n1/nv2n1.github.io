---
title: "cap_getmode(2)"
name: "cap_getmode"
section: "2"
letter: "c"
url: "/docs/linux/man/2-cap_getmode/"
description: "cap_enter, cap_getmode – Capability mode system calls"
---

<p><code>cap_enter</code>, <code>cap_getmode</code> – Capability mode system calls</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/capsicum.h&gt;
int
cap_enter(void);
int
cap_getmode(u_int *modep);</code></pre><h2>DESCRIPTION</h2>
<p><code>cap_enter</code>() places the current process into capability mode, a mode of execution in which processes may only issue system calls operating on file descriptors or reading limited global system state. Access to global name spaces, such as file system or IPC name spaces, is prevented. If the process is already in a capability mode sandbox, the system call is a no-op. Future process descendants created with <a href="/docs/linux/man/2-fork/">fork</a>(2) or pdfork(2) will be placed in capability mode from inception.</p>
<p>When combined with cap_rights_limit(2), cap_ioctls_limit(2), cap_fcntls_limit(2), <code>cap_enter</code>() may be used to create kernel-enforced sandboxes in which appropriately-crafted applications or application components may be run.</p>
<p><code>cap_getmode</code>() returns a flag indicating whether or not the process is in a capability mode sandbox.</p> <h2>RUN-TIME SETTINGS</h2>
<p>If the <code>kern.trap_enotcap</code> sysctl MIB is set to a non-zero value, then for any process executing in a capability mode sandbox, any syscall which results in either an <code>ENOTCAPABLE</code> or <code>ECAPMODE</code> error also generates the synchronous <code>SIGTRAP</code> signal to the thread on the syscall return. On signal delivery, the <var>si_errno</var> member of the <var>siginfo</var> signal handler parameter is set to the syscall error value, and the <var>si_code</var> member is set to <code>TRAP_CAP</code>.</p>
<p>See also the <code>PROC_TRAPCAP_CTL</code> and <code>PROC_TRAPCAP_STATUS</code> operations of the procctl(2) function for similar per-process functionality.</p> <h2>CAVEAT</h2>
<p>Creating effective process sandboxes is a tricky process that involves identifying the least possible rights required by the process and then passing those rights into the process in a safe manner. Consumers of <code>cap_enter</code>() should also be aware of other inherited rights, such as access to VM resources, memory contents, and other process properties that should be considered. It is advisable to use fexecve(2) to create a runtime environment inside the sandbox that has as few implicitly acquired rights as possible.</p> <h2>RETURN VALUES</h2>
<p>The <code>cap_enter</code>() and <code>cap_getmode</code>() functions return the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p>
<p>When the process is in capability mode, <code>cap_getmode</code>() sets the flag to a non-zero value. A zero value means the process is not in capability mode.</p> <h2>ERRORS</h2>
<p>The <code>cap_enter</code>() and <code>cap_getmode</code>() system calls will fail if:</p>
<dl> 
<dt>[<code>ENOSYS</code>]</dt> 
<dd>The kernel is compiled without: <p><code>options CAPABILITY_MODE</code></p> </dd>
</dl>
<p>The <code>cap_getmode</code>() system call may also return the following error:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>Pointer <var>modep</var> points outside the process's allocated address space.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cap_fcntls_limit(2), cap_ioctls_limit(2), cap_rights_limit(2), fexecve(2), procctl(2), cap_sandboxed(3), capsicum(4), sysctl(9)</p> <h2>HISTORY</h2>
<p>The <code>cap_getmode</code>() system call first appeared in FreeBSD 8.3. Support for capabilities and capabilities mode was developed as part of the TrustedBSD Project.</p> <h2>AUTHORS</h2>
<p>These functions and the capability facility were created by Robert N. M. Watson at the University of Cambridge Computer Laboratory with support from a grant from Google, Inc.</p>
