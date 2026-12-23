---
title: "proc_pid_mem(5)"
name: "proc_pid_mem"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_mem/"
description: "/proc/pid/mem – memory"
---

<p>/proc/pid/mem – memory</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/mem</i></dt> 
<dd>This file can be used to access the pages of a process's memory through <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), and <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2).</dd>
<dd>Permission to access this file is governed by a ptrace access mode <b>PTRACE_MODE_ATTACH_FSCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
