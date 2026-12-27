---
title: "writeback.bt(8)"
name: "writeback-bt"
section: "8"
letter: "w"
url: "/docs/linux/man/8-writeback-bt/"
description: "writeback.bt – Trace file system writeback events with details. Uses bpftrace/eBPF."
---

<p>writeback.bt – Trace file system writeback events with details. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>writeback.bt</code></pre><h2>DESCRIPTION</h2>
<p>This traces when file system dirtied pages are flushed to disk by kernel writeback, and prints details including when the event occurred, and the duration of the event. This can be useful for correlating these times with other performance problems, and if there is a match, it would be a clue that the problem may be caused by writeback. How quickly the kernel does writeback can be tuned: see the kernel docs, eg, vm.dirty_writeback_centisecs.</p>
<p>This uses the tracepoint:writeback:writeback_start and tracepoint:writeback:writeback_written tracepoints.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all writeback events with timestamps and latency details:</dt> 
<dd># <b>writeback.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time that the writeback event completed, in %H:%M:%S format.</dd> 
<dt>DEVICE</dt> 
<dd>Device name in major:minor number format.</dd> 
<dt>PAGES</dt> 
<dd>Pages written during writeback.</dd> 
<dt>REASON</dt> 
<dd>Reason for the writeback event. This may be &quot;background&quot;, &quot;vmscan&quot;, &quot;sync&quot;, &quot;periodic&quot;, etc.</dd> 
<dt>ms</dt> 
<dd>Duration of the writeback event in milliseconds.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Since writeback events are expected to be infrequent (&lt;10/sec), the overhead of this tool is expected to be negligible (near 0%).</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>biosnoop.bt(8)</p>
