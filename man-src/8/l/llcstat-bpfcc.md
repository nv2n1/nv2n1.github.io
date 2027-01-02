---
title: "llcstat-bpfcc(8)"
name: "llcstat-bpfcc"
section: "8"
letter: "l"
url: "/docs/linux/man/8-llcstat-bpfcc/"
description: "llcstat – Summarize CPU cache references and misses by process. Uses Linux eBPF/bcc."
---

<p>llcstat – Summarize CPU cache references and misses by process. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>llcstat [-h] [-c SAMPLE_PERIOD] [duration]</code></pre><h2>DESCRIPTION</h2>
<p>llcstat instruments CPU cache references and cache misses system-side, and summarizes them by PID and CPU. These events have different meanings on different architecture. For x86-64, they mean misses and references to LLC. This can be useful to locate and debug performance issues caused by cache hit rate.</p>
<p>This works by sampling corresponding events defined in uapi/linux/perf_event.h, namely PERF_COUNT_HW_CACHE_REFERENCES and PERF_COUNT_HW_CACHE_MISSES, using BPF perf event tracing. Upon each sampled event, the attached BPF program records the PID and CPU ID on which the event happened, and stores it in table.</p>
<p>This makes use of a Linux 4.9 feature (BPF_PROG_TYPE_PERF_EVENT).</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-c SAMPLE_PERIOD</dt> 
<dd>Sample one in this many cache reference and cache miss events.</dd> 
<dt>-t</dt> 
<dd>Summarize cache references and misses by PID/TID</dd> 
<dt>duration</dt> 
<dd>Duration to trace, in seconds.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Sample one in 100 events, trace for 20 seconds:</dt> 
<dd># <b>llcstat -c 100 20</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>NAME</dt> 
<dd>Process name</dd> 
<dt>CPU</dt> 
<dd>CPU ID</dd> 
<dt>REFERENCE</dt> 
<dd>Number of cache reference events</dd> 
<dt>MISS</dt> 
<dd>Number of cache miss events</dd> 
<dt>HIT%</dt> 
<dd>Cache hit ratio</dd>
</dl> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Teng Qin</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Perf can be used as a generic event counter tool. An example for LLC:</dt> 
<dd># <b>perf top -e cache-misses -e cache-references -a -ns pid,cpu,comm</b></dd>
</dl>
