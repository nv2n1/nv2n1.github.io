---
title: "proc_cpuinfo(5)"
name: "proc_cpuinfo"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_cpuinfo/"
description: "/proc/cpuinfo – CPU and system architecture information"
---

<p>/proc/cpuinfo – CPU and system architecture information</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/cpuinfo</i></dt> 
<dd>This is a collection of CPU and system architecture dependent items, for each supported architecture a different list. Two common entries are <i>processor</i> which gives CPU number and <i>bogomips</i>; a system constant that is calculated during kernel initialization. SMP machines have information for each CPU. The <b><a href="/docs/linux/man/1-lscpu/">lscpu</a></b>(1) command gathers its information from this file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
