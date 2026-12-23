---
title: "proc_pid_wchan(5)"
name: "proc_pid_wchan"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_wchan/"
description: "/proc/pid/wchan – wait channel"
---

<p>/proc/pid/wchan – wait channel</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/wchan</i> (since Linux 2.6.0)</dt> 
<dd>The symbolic name corresponding to the location in the kernel where the process is sleeping.</dd>
<dd>Permission to access this file is governed by a ptrace access mode <b>PTRACE_MODE_READ_FSCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
