---
title: "proc_pid_timerslack_ns(5)"
name: "proc_pid_timerslack_ns"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_timerslack_ns/"
description: "/proc/pid/timerslack_ns – timer slack in nanoseconds"
---

<p>/proc/pid/timerslack_ns – timer slack in nanoseconds</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/timerslack_ns</i> (since Linux 4.6)</dt> 
<dd>This file exposes the process's &quot;current&quot; timer slack value, expressed in nanoseconds. The file is writable, allowing the process's timer slack value to be changed. Writing 0 to this file resets the &quot;current&quot; timer slack to the &quot;default&quot; timer slack value. For further details, see the discussion of <b>PR_SET_TIMERSLACK</b> in <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2).</dd>
<dd>Initially, permission to access this file was governed by a ptrace access mode <b>PTRACE_MODE_ATTACH_FSCREDS</b> check (see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2)). However, this was subsequently deemed too strict a requirement (and had the side effect that requiring a process to have the <b>CAP_SYS_PTRACE</b> capability would also allow it to view and change any process's memory). Therefore, since Linux 4.9, only the (weaker) <b>CAP_SYS_NICE</b> capability is required to access this file.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
