---
title: "sched_ule(4)"
name: "sched_ule"
section: "4"
letter: "s"
url: "/docs/linux/man/4-sched_ule/"
description: "sched_ule – ULE scheduler"
---

<p><code>sched_ule</code> – ULE scheduler</p> <h2>SYNOPSIS</h2>
<pre><code>options SCHED_ULE</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sched_ule</code> scheduler provides a number of advanced scheduler features not present in sched_4bsd(4), the traditional system scheduler. These features address SMP and interactivity and include:</p>

<ul> <li>Thread CPU affinity.</li> <li>CPU topology awareness, including for hyper-threading.</li> <li>Per-CPU run queues.</li> <li>Interactivity heuristics that detect interactive applications and schedules them preferentially under high load.</li>
</ul>
<p>The following sysctls are relevant to the operation of <code>sched_ule</code>:</p>
<dl> 
<dt><var>kern.sched.name</var></dt> 
<dd>This read-only sysctl reports the name of the active scheduler.</dd> 
<dt><var>kern.sched.quantum</var></dt> 
<dd>This read-write sysctl reports or sets the length of the quantum (in micro-seconds) granted to a thread.</dd>
</dl> <h2>SEE ALSO</h2>
<p>sched_4bsd(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>sched_ule</code> scheduler first appeared in FreeBSD 5.1.</p> <h2>AUTHORS</h2>
<p>Jeff Roberson &lt;<a href="mailto:jeff@FreeBSD.org">jeff@FreeBSD.org</a>&gt;</p>
