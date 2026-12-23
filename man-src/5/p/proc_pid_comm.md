---
title: "proc_pid_comm(5)"
name: "proc_pid_comm"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_comm/"
description: "/proc/pid/comm – command name"
---

<p>/proc/pid/comm – command name</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/comm</i> (since Linux 2.6.33)</dt> 
<dd>This file exposes the process's <i>comm</i> value—that is, the command name associated with the process. Different threads in the same process may have different <i>comm</i> values, accessible via <i>/proc/</i>pid<i>/task/</i>tid<i>/comm</i>. A thread may modify its <i>comm</i> value, or that of any of other thread in the same thread group (see the discussion of <b>CLONE_THREAD</b> in <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2)), by writing to the file <i>/proc/self/task/</i>tid<i>/comm</i>. Strings longer than <b>TASK_COMM_LEN</b> (16) characters (including the terminating null byte) are silently truncated.</dd>
<dd>This file provides a superset of the <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) <b>PR_SET_NAME</b> and <b>PR_GET_NAME</b> operations, and is employed by <b><a href="/docs/linux/man/3-pthread_setname_np/">pthread_setname_np</a></b>(3) when used to rename threads other than the caller. The value in this file is used for the <i>%e</i> specifier in <i>/proc/sys/kernel/core_pattern</i>; see <b><a href="/docs/linux/man/5-core/">core</a></b>(5).</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
