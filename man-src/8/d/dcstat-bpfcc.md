---
title: "dcstat-bpfcc(8)"
name: "dcstat-bpfcc"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dcstat-bpfcc/"
description: "dcstat – Directory entry cache (dcache) stats. Uses Linux eBPF/bcc."
---

<p>dcstat – Directory entry cache (dcache) stats. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>dcstat [interval [count]]</code></pre><h2>DESCRIPTION</h2>
<p>The Linux directory entry cache (dcache) improves the performance of file and directory name lookups. This tool provides per-second summary statistics of dcache performance.</p>
<p>This uses kernel dynamic tracing of kernel functions, lookup_fast() and d_lookup(), which will need to be modified to match kernel changes.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Print summaries each second:</dt> 
<dd># <b>dcstat</b></dd> 
<dt>Print output every five seconds, three times:</dt> 
<dd># <b>dcstat 5 3</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>REFS/s</dt> 
<dd>Number dcache lookups (references) per second.</dd> 
<dt>SLOW/s</dt> 
<dd>Number of dcache lookups that failed the lookup_fast() path and executed the lookup_slow() path instead.</dd> 
<dt>MISS/s</dt> 
<dd>Number of dcache misses (failed both fast and slow lookups).</dd> 
<dt>HIT%</dt> 
<dd>Percentage of dcache hits over total references.</dd>
</dl> <h2>OVERHEAD</h2>
<p>The overhead depends on the frequency of file and directory name lookups. While the per-event overhead is low, some applications may make over 100k lookups per second, and the low per-event overhead will begin to add up, and could begin to be measurable (over 10% CPU usage). Measure in a test environment.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>dcsnoop(8)</p>
