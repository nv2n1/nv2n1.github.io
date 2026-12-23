---
title: "proc_pid_auxv(5)"
name: "proc_pid_auxv"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_auxv/"
description: "/proc/pid/auxv – exec(3) information"
---

<p>/proc/pid/auxv – <a href="/docs/linux/man/3-exec/">exec</a>(3) information</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/auxv</i> (since Linux 2.6.0)</dt> 
<dd>This contains the contents of the ELF interpreter information passed to the process at exec time. The format is one <i>unsigned long</i> ID plus one <i>unsigned long</i> value for each entry. The last entry contains two zeros. See also <b><a href="/docs/linux/man/3-getauxval/">getauxval</a></b>(3).</dd>
<dd>Permission to access this file is governed by a ptrace access mode <b>PTRACE_MODE_READ_FSCREDS</b> check; see <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2).</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
