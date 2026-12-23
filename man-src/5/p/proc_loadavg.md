---
title: "proc_loadavg(5)"
name: "proc_loadavg"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_loadavg/"
description: "/proc/loadavg – load average"
---

<p>/proc/loadavg – load average</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/loadavg</i></dt> 
<dd>The first three fields in this file are load average figures giving the number of jobs in the run queue (state R) or waiting for disk I/O (state D) averaged over 1, 5, and 15 minutes. They are the same as the load average numbers given by <b><a href="/docs/linux/man/1-uptime/">uptime</a></b>(1) and other programs. The fourth field consists of two numbers separated by a slash (/). The first of these is the number of currently runnable kernel scheduling entities (processes, threads). The value after the slash is the number of kernel scheduling entities that currently exist on the system. The fifth field is the PID of the process that was most recently created on the system.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
