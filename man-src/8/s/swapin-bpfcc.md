---
title: "swapin-bpfcc(8)"
name: "swapin-bpfcc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-swapin-bpfcc/"
description: "swapin – Count swapins by process. Uses BCC/eBPF."
---

<p>swapin – Count swapins by process. Uses BCC/eBPF.</p> <h2>SYNOPSIS</h2>
<p>swapin</p><dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-T</b>, <b>--notime</b></dt> 
<dd>do not show the timestamp (HH:MM:SS)</dd>
</dl><h2>DESCRIPTION</h2>
<p>This tool counts swapins by process, to show which process is affected by swapping (if swap devices are in use). This can explain a significant source of application latency, if it has began swapping due to memory pressure on the system.</p>
<p>This works by tracing the swap_readpage() kernel function using dynamic instrumentation. This tool may need maintenance to keep working if that function changes in later kernels.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and BCC.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Count swapins by process, showing per-second summaries.</dt> 
<dd># <b>swapin</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>1st</dt> 
<dd>The process name.</dd> 
<dt>2nd</dt> 
<dd>The process ID.</dd> 
<dt>3rd</dt> 
<dd>The count of swapins during that interval.</dd>
</dl> <h2>OVERHEAD</h2>
<p>The rate of swapins should be low (bounded by swapin device IOPS), such that the overhead of this tool is expected to be negligible.</p> <h2>SOURCE</h2>
<p>This originated as a bpftrace tool from the book &quot;BPF Performance Tools&quot;, published by Addison Wesley (2019):</p>
<dl> 
 
<dd>http://www.brendangregg.com/bpf-performance-tools-book.html</dd>
</dl>
<p>See the book for more documentation on this tool.</p>
<p>This version is in the BCC repository:</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-swapon/">swapon</a>(8)</p>
