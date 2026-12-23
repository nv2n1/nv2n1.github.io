---
title: "proc_pid_oom_score(5)"
name: "proc_pid_oom_score"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_oom_score/"
description: "/proc/pid/oom_score – OOM-killer score"
---

<p>/proc/pid/oom_score – OOM-killer score</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/oom_score</i> (since Linux 2.6.11)</dt> 
<dd>This file displays the current score that the kernel gives to this process for the purpose of selecting a process for the OOM-killer. A higher score means that the process is more likely to be selected by the OOM-killer. The basis for this score is the amount of memory used by the process, with increases (+) or decreases (-) for factors including:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>whether the process is privileged (-).</dd>
<dd>Before Linux 2.6.36 the following factors were also used in the calculation of oom_score:</dd></dl> <dl> 
<dt>•</dt> 
<dd>whether the process creates a lot of children using <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) (+);</dd> 
<dt>•</dt> 
<dd>whether the process has been running a long time, or has used a lot of CPU time (-);</dd> 
<dt>•</dt> 
<dd>whether the process has a low nice value (i.e., &gt; 0) (+); and</dd> 
<dt>•</dt> 
<dd>whether the process is making direct hardware access (-).</dd>
<dd>The <i>oom_score</i> also reflects the adjustment specified by the <i>oom_score_adj</i> or <i>oom_adj</i> setting for the process.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b>proc_pid_oom_score_adj</b>(5)</p>
