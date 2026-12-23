---
title: "proc_pid_syscall(5)"
name: "proc_pid_syscall"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_syscall/"
description: "/proc/pid/syscall – currently executed system call"
---

<p>/proc/pid/syscall – currently executed system call</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/syscall</i> (since Linux 2.6.27)</dt> 
<dd>This file exposes the system call number and argument registers for the system call currently being executed by the process, followed by the values of the stack pointer and program counter registers. The values of all six argument registers are exposed, although most system calls use fewer registers.</dd>
<dd>If the process is blocked, but not in a system call, then the file displays -1 in place of the system call number, followed by just the values of the stack pointer and program counter. If process is not blocked, then the file contains just the string &quot;running&quot;.</dd> 
 
<dd>This file is present only if the kernel was configured with <b>CONFIG_HAVE_ARCH_TRACEHOOK</b>.</dd> 
 
<dd>Permission to access this file is governed by a ptrace access mode <b>PTRACE_MODE_ATTACH_FSCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
