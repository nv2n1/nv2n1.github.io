---
title: "proc_sysrq-trigger(5)"
name: "proc_sysrq-trigger"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_sysrq-trigger/"
description: "/proc/sysrq-trigger – SysRq function"
---

<p>/proc/sysrq-trigger – SysRq function</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/sysrq-trigger</i> (since Linux 2.4.21)</dt> 
<dd>Writing a character to this file triggers the same SysRq function as typing ALT-SysRq-&lt;character&gt; (see the description of <i>/proc/sys/kernel/sysrq</i>). This file is normally writable only by <i>root</i>. For further details see the Linux kernel source file <i>Documentation/admin-guide/sysrq.rst</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
