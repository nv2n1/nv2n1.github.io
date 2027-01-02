---
title: "slabratetop-bpfcc(8)"
name: "slabratetop-bpfcc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slabratetop-bpfcc/"
description: "slabratetop – Kernel SLAB/SLUB memory cache allocation rate top. Uses Linux BPF/bcc."
---

<p>slabratetop – Kernel SLAB/SLUB memory cache allocation rate top. Uses Linux BPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>slabratetop [-h] [-C] [-r MAXROWS] [interval] [count]</code></pre><h2>DESCRIPTION</h2>
<p>This is top for the the rate of kernel SLAB/SLUB memory allocations. It works by tracing kmem_cache_alloc() calls, a commonly used interface for kernel memory allocation (SLAB or SLUB). It summarizes the rate and total bytes allocated of these calls per interval: the activity. Compare this to <a href="/docs/linux/man/1-slabtop/">slabtop</a>(1), which shows the current static volume of the caches.</p>
<p>This tool uses kernel dynamic tracing of the kmem_cache_alloc() function.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-C</dt> 
<dd>Don't clear the screen.</dd> 
<dt>-r MAXROWS</dt> 
<dd>Maximum number of rows to print. Default is 20.</dd> 
<dt>interval</dt> 
<dd>Interval between updates, seconds.</dd> 
<dt>count</dt> 
<dd>Number of interval summaries.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Summarize active kernel SLAB/SLUB calls (kmem_cache_alloc()), showing the top 20 caches every second:</dt> 
<dd># <b>slabratetop</b></dd> 
<dt>Don't clear the screen, and top 8 rows only:</dt> 
<dd># <b>slabratetop -Cr 8</b></dd> 
<dt>5 second summaries, 10 times only:</dt> 
<dd># <b>slabratetop 5 10</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>loadavg:</dt> 
<dd>The contents of /proc/loadavg</dd> 
<dt>CACHE</dt> 
<dd>Kernel cache name.</dd> 
<dt>ALLOCS</dt> 
<dd>Allocations (number of calls).</dd> 
<dt>BYTES</dt> 
<dd>Total bytes allocated.</dd>
</dl> <h2>OVERHEAD</h2>
<p>If kmem_cache_alloc() is called at a high rate (eg, &gt;100k/second) the overhead of this tool might begin to be measurable. The rate can be seen in the ALLOCS column of the output.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-slabtop/">slabtop</a>(1)</p>
