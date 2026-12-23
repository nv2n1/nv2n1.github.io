---
title: "proc_pid_stack(5)"
name: "proc_pid_stack"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_stack/"
description: "/proc/pid/stack – kernel stack"
---

<p>/proc/pid/stack – kernel stack</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/stack</i> (since Linux 2.6.29)</dt> 
<dd>This file provides a symbolic trace of the function calls in this process's kernel stack. This file is provided only if the kernel was built with the <b>CONFIG_STACKTRACE</b> configuration option.</dd>
<dd>Permission to access this file is governed by a ptrace access mode <b>PTRACE_MODE_ATTACH_FSCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
