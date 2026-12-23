---
title: "proc_pid_seccomp(5)"
name: "proc_pid_seccomp"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_seccomp/"
description: "/proc/pid/seccomp – secure computing mode"
---

<p>/proc/pid/seccomp – secure computing mode</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/seccomp</i> (Linux 2.6.12 to Linux 2.6.22)</dt> 
<dd>This file can be used to read and change the process's secure computing (seccomp) mode setting. It contains the value 0 if the process is not in seccomp mode, and 1 if the process is in strict seccomp mode (see <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2)). Writing 1 to this file places the process irreversibly in strict seccomp mode. (Further attempts to write to the file fail with the <b>EPERM</b> error.)</dd>
<dd>In Linux 2.6.23, this file went away, to be replaced by the <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) <b>PR_GET_SECCOMP</b> and <b>PR_SET_SECCOMP</b> operations (and later by <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2) and the <i>Seccomp</i> field in <i>/proc/</i>pid<i>/status</i>).</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
