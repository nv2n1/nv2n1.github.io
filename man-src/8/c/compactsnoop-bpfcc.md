---
title: "compactsnoop-bpfcc(8)"
name: "compactsnoop-bpfcc"
section: "8"
letter: "c"
url: "/docs/linux/man/8-compactsnoop-bpfcc/"
description: "compactsnoop – Trace compact zone events. Uses Linux eBPF/bcc."
---

<p>compactsnoop – Trace compact zone events. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>compactsnoop [-h] [-T] [-p PID] [-d DURATION] [-K] [-e]</code></pre><h2>DESCRIPTION</h2>
<p>compactsnoop traces the compact zone events, showing which processes are allocing pages with memory compaction. This can be useful for discovering when compact_stall (/proc/vmstat) continues to increase, whether it is caused by some critical processes or not.</p>
<p>This works by tracing the compact zone events using raw_tracepoints and one kretprobe.</p>
<p>For the Centos 7.6 (3.10.x kernel), see the version under tools/old, which uses an older memory compaction mechanism.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-T</dt> 
<dd>Include a timestamp column.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd> 
<dt>-d DURATION</dt> 
<dd>Total duration of trace in seconds.</dd> 
<dt>-K</dt> 
<dd>Output kernel stack trace</dd> 
<dt>-e</dt> 
<dd>Show extended fields.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all compact zone events:</dt> 
<dd># <b>compactsnoop</b></dd> 
<dt>Trace all compact zone events, for 10 seconds only:</dt> 
<dd># <b>compactsnoop -d 10</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of the call, in seconds.</dd> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>NODE</dt> 
<dd>Memory node</dd> 
<dt>ZONE</dt> 
<dd>Zone of the node (such as DMA, DMA32, NORMAL eg)</dd> 
<dt>ORDER</dt> 
<dd>Shows which order alloc cause memory compaction, -1 means all orders (eg: write to /proc/sys/vm/compact_memory)</dd> 
<dt>MODE</dt> 
<dd>SYNC OR ASYNC</dd> 
<dt>FRAGIDX (extra column)</dt> 
<dd>The FRAGIDX is short for fragmentation index, which only makes sense if an allocation of a requested size would fail. If that is true, the fragmentation index indicates whether external fragmentation or a lack of memory was the problem. The value can be used to determine if page reclaim or compaction should be used.</dd>
</dl>
<p> <br/> Index is between 0 and 1 so return within 3 decimal places</p>
<p> <br/> 0 =&gt; allocation would fail due to lack of memory</p>
<p> <br/> 1 =&gt; allocation would fail due to fragmentation</p>
<dl> 
<dt>MIN (extra column)</dt> 
<dd>The min watermark of the zone</dd> 
<dt>LOW (extra column)</dt> 
<dd>The low watermark of the zone</dd> 
<dt>HIGH (extra column)</dt> 
<dd>The high watermark of the zone</dd> 
<dt>FREE (extra column)</dt> 
<dd>The nr_free_pages of the zone</dd> 
<dt>LAT(ms)</dt> 
<dd>compact zone's latency</dd> 
<dt>STATUS</dt> 
<dd>The compaction's result.</dd>
</dl>
<p> <br/> For (CentOS 7.6's kernel), the status include:</p>
<p> <br/> &quot;skipped&quot; (COMPACT_SKIPPED): compaction didn't start as it was not possible or direct reclaim was more suitable</p>
<p> <br/> &quot;continue&quot; (COMPACT_CONTINUE): compaction should continue to another pageblock</p>
<p> <br/> &quot;partial&quot; (COMPACT_PARTIAL): direct compaction partially compacted a zone and there are suitable pages</p>
<p> <br/> &quot;complete&quot; (COMPACT_COMPLETE): The full zone was compacted</p>
<p> <br/> For (kernel 4.7 and above):</p>
<p> <br/> &quot;not_suitable_zone&quot; (COMPACT_NOT_SUITABLE_ZONE): For more detailed tracepoint output - internal to compaction</p>
<p> <br/> &quot;skipped&quot; (COMPACT_SKIPPED): compaction didn't start as it was not possible or direct reclaim was more suitable</p>
<p> <br/> &quot;deferred&quot; (COMPACT_DEFERRED): compaction didn't start as it was deferred due to past failures</p>
<p> <br/> &quot;no_suitable_page&quot; (COMPACT_NOT_SUITABLE_PAGE): For more detailed tracepoint output - internal to compaction</p>
<p> <br/> &quot;continue&quot; (COMPACT_CONTINUE): compaction should continue to another pageblock</p>
<p> <br/> &quot;complete&quot; (COMPACT_COMPLETE): The full zone was compacted scanned but wasn't successful to compact suitable pages.</p>
<p> <br/> &quot;partial_skipped&quot; (COMPACT_PARTIAL_SKIPPED): direct compaction has scanned part of the zone but wasn't successful to compact suitable pages.</p>
<p> <br/> &quot;contended&quot; (COMPACT_CONTENDED): compaction terminated prematurely due to lock contentions</p>
<p> <br/> &quot;success&quot; (COMPACT_SUCCESS): direct compaction terminated after concluding that the allocation should now succeed</p>
 <h2>OVERHEAD</h2>
<p>This traces the kernel compact zone kprobe/kretprobe or raw_tracepoints and prints output for each event. As the rate of this is generally expected to be low (&lt; 1000/s), the overhead is also expected to be negligible.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Wenbo Zhang</p>
