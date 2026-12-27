---
title: "cpuwalk.bt(8)"
name: "cpuwalk-bt"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cpuwalk-bt/"
description: "cpuwalk.bt – Sample which CPUs are executing processes.. Uses bpftrace/eBPF."
---

<p>cpuwalk.bt – Sample which CPUs are executing processes.. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>cpuwalk.bt</code></pre><h2>DESCRIPTION</h2>
<p>This tool samples CPUs at 99 Hertz, then prints a histogram showing which CPUs were active. 99 Hertz is used to avoid lockstep sampling that would skew results. This tool can help identify if your application's workload is evenly using the CPUs, or if there is an imbalance problem.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Sample CPUs and print a summary on Ctrl-C:</dt> 
<dd># <b>cpuwalk.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>1st, 2nd</dt> 
<dd>The CPU is shown in the first field, after the &quot;[&quot;. Disregard the second field.</dd> 
<dt>3rd</dt> 
<dd>A column showing the number of samples for this CPU.</dd> 
<dt>4th</dt> 
<dd>This is an ASCII histogram representing the count column.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This should be negligible.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mpstat/">mpstat</a>(1)</p>
