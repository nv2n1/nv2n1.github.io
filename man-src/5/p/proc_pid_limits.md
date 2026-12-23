---
title: "proc_pid_limits(5)"
name: "proc_pid_limits"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_limits/"
description: "/proc/pid/limits – resource limits"
---

<p>/proc/pid/limits – resource limits</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/limits</i> (since Linux 2.6.24)</dt> 
<dd>This file displays the soft limit, hard limit, and units of measurement for each of the process's resource limits (see <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2)). Up to and including Linux 2.6.35, this file is protected to allow reading only by the real UID of the process. Since Linux 2.6.36, this file is readable by all users on the system.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
