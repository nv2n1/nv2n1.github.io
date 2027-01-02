---
title: "dcsnoop-bpfcc(8)"
name: "dcsnoop-bpfcc"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dcsnoop-bpfcc/"
description: "dcsnoop – Trace directory entry cache (dcache) lookups. Uses Linux eBPF/bcc."
---

<p>dcsnoop – Trace directory entry cache (dcache) lookups. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>dcsnoop [-h] [-a]</code></pre><h2>DESCRIPTION</h2>
<p>By default, this traces every failed dcache lookup (cache miss), and shows the process performing the lookup and the filename requested. A -a option can be used to show all lookups, not just failed ones.</p>
<p>The output of this tool can be verbose, and is intended for further investigations of dcache performance beyond dcstat(8), which prints per-second summaries.</p>
<p>This uses kernel dynamic tracing of the d_lookup() function, and will need and will need updating to match any changes to this function.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-a</dt> 
<dd>Trace references, not just failed lookups.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace failed dcache lookups:</dt> 
<dd># <b>dcsnoop</b></dd> 
<dt>Trace all dcache lookups:</dt> 
<dd># <b>dcsnoop -a</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of lookup, in seconds.</dd> 
<dt>PID</dt> 
<dd>Process ID.</dd> 
<dt>COMM</dt> 
<dd>Process name.</dd> 
<dt>T</dt> 
<dd>Type: R == reference (only visible with -a), M == miss. A miss will print two lines, one for the reference, and one for the miss.</dd> 
<dt>FILE</dt> 
<dd>The file name component that was being looked up. This contains trailing pathname components (after '/'), which will be the subject of subsequent lookups.</dd>
</dl> <h2>OVERHEAD</h2>
<p>File name lookups can be frequent (depending on the workload), and this tool prints a line for each failed lookup, and with -a, each reference as well. The output may be verbose, and the incurred overhead, while optimized to some extent, may still be from noticeable to significant. This is only really intended for deeper investigations beyond dcstat(8), when absolutely necessary. Measure and quantify the overhead in a test environment before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>dcstat(1)</p>
