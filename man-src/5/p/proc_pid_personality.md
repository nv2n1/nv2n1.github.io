---
title: "proc_pid_personality(5)"
name: "proc_pid_personality"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_personality/"
description: "/proc/pid/personality – execution domain"
---

<p>/proc/pid/personality – execution domain</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/personality</i> (since Linux 2.6.28)</dt> 
<dd>This read-only file exposes the process's execution domain, as set by <b><a href="/docs/linux/man/2-personality/">personality</a></b>(2). The value is displayed in hexadecimal notation.</dd>
<dd>Permission to access this file is governed by a ptrace access mode <b>PTRACE_MODE_ATTACH_FSCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
