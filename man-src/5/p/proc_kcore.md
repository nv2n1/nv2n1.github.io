---
title: "proc_kcore(5)"
name: "proc_kcore"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_kcore/"
description: "/proc/kcore – physical memory"
---

<p>/proc/kcore – physical memory</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/kcore</i></dt> 
<dd>This file represents the physical memory of the system and is stored in the ELF core file format. With this pseudo-file, and an unstripped kernel (<i>/usr/src/linux/vmlinux</i>) binary, GDB can be used to examine the current state of any kernel data structures.</dd>
<dd>The total length of the file is the size of physical memory (RAM) plus 4 KiB.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
