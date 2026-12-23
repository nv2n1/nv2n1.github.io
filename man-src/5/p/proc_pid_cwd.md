---
title: "proc_pid_cwd(5)"
name: "proc_pid_cwd"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_cwd/"
description: "/proc/pid/cwd – symbolic link to current working directory"
---

<p>/proc/pid/cwd – symbolic link to current working directory</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/cwd</i></dt> 
<dd>This is a symbolic link to the current working directory of the process. To find out the current working directory of process 20, for instance, you can do this:</dd>
<dd><pre>$<b> cd /proc/20/cwd; pwd -P</b>
    </pre> </dd> 
 
<dd>In a multithreaded process, the contents of this symbolic link are not available if the main thread has already terminated (typically by calling <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3)).</dd> 
 
<dd>Permission to dereference or read (<b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2)) this symbolic link is governed by a ptrace access mode <b>PTRACE_MODE_READ_FSCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
