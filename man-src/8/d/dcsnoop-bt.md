---
title: "dcsnoop.bt(8)"
name: "dcsnoop-bt"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dcsnoop-bt/"
description: "dcsnoop.bt – Trace directory entry cache (dcache) lookups. Uses bpftrace/eBPF."
---

<p>dcsnoop.bt – Trace directory entry cache (dcache) lookups. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>dcsnoop.bt</code></pre><h2>DESCRIPTION</h2>
<p>By default, this traces every dcache lookup, and shows the process performing the lookup and the filename requested.</p>
<p>The output of this tool can be verbose, and is intended for further investigations of dcache performance beyond dcstat(8), which prints per-second summaries.</p>
<p>This uses kernel dynamic tracing of the d_lookup() function, and will need and will need updating to match any changes to this function.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all dcache lookups:</dt> 
<dd># <b>dcsnoop.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(ms)</dt> 
<dd>Time of lookup, in milliseconds.</dd> 
<dt>PID</dt> 
<dd>Process ID.</dd> 
<dt>COMM</dt> 
<dd>Process name.</dd> 
<dt>T</dt> 
<dd>Type: R == reference, M == miss. A miss will print two lines, one for the reference, and one for the miss.</dd> 
<dt>FILE</dt> 
<dd>The file name component that was being looked up. This contains trailing pathname components (after '/'), which will be the subject of subsequent lookups.</dd>
</dl> <h2>OVERHEAD</h2>
<p>File name lookups can be frequent (depending on the workload), and this tool prints a line for each failed lookup, and with -a, each reference as well. The output may be verbose, and the incurred overhead, while optimized to some extent, may still be from noticeable to significant. This is only really intended for deeper investigations beyond dcstat(8), when absolutely necessary. Measure and quantify the overhead in a test environment before use.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>This is a bpftrace version of the bcc tool of the same name. The bcc tool may provide more options and customizations.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>dcstat(8)</p>
