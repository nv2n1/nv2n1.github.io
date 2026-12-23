---
title: "proc_pid_environ(5)"
name: "proc_pid_environ"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_environ/"
description: "/proc/pid/environ – initial environment"
---

<p>/proc/pid/environ – initial environment</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/environ</i></dt> 
<dd>This file contains the initial environment that was set when the currently executing program was started via <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2). The entries are separated by null bytes ('\0'), and there may be a null byte at the end. Thus, to print out the environment of process 1, you would do:</dd>
<dd><pre>$<b> cat /proc/1/environ | tr '\000' '\n'</b>
    </pre> </dd> 
 
<dd>If, after an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), the process modifies its environment (e.g., by calling functions such as <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3) or modifying the <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7) variable directly), this file will <i>not</i> reflect those changes.</dd> 
 
<dd>Furthermore, a process may change the memory location that this file refers via <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) operations such as <b>PR_SET_MM_ENV_START</b>.</dd> 
 
<dd>Permission to access this file is governed by a ptrace access mode <b>PTRACE_MODE_READ_FSCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
