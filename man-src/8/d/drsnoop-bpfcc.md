---
title: "drsnoop-bpfcc(8)"
name: "drsnoop-bpfcc"
section: "8"
letter: "d"
url: "/docs/linux/man/8-drsnoop-bpfcc/"
description: "drsnoop – Trace direct reclaim events. Uses Linux eBPF/bcc."
---

<p>drsnoop – Trace direct reclaim events. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>drsnoop [-h] [-T] [-U] [-p PID] [-t TID] [-u UID] [-d DURATION] [-n name] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>drsnoop trace direct reclaim events, showing which processes are allocing pages with direct reclaiming. This can be useful for discovering when allocstall (/p- roc/vmstat) continues to increase, whether it is caused by some critical proc- esses or not.</p>
<p>This works by tracing the direct reclaim events using kernel tracepoints.</p>
<p>This makes use of a Linux 4.4 feature (bpf_perf_event_output()); for kernels older than 4.4, see the version under tools/old, which uses an older mechanism.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-T</dt> 
<dd>Include a timestamp column.</dd> 
<dt>-U</dt> 
<dd>Show UID.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd> 
<dt>-t TID</dt> 
<dd>Trace this thread ID only (filtered in-kernel).</dd> 
<dt>-u UID</dt> 
<dd>Trace this UID only (filtered in-kernel).</dd> 
<dt>-d DURATION</dt> 
<dd>Total duration of trace in seconds.</dd> 
<dt>-n name</dt> 
<dd>Only print processes where its name partially matches 'name' -v verbose Run in verbose mode. Will output system memory state</dd> 
<dt>-v</dt> 
<dd>show system memory state</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all direct reclaim events:</dt> 
<dd># <b>drsnoop</b></dd> 
<dt>Trace all direct reclaim events, for 10 seconds only:</dt> 
<dd># <b>drsnoop -d 10</b></dd> 
<dt>Trace all direct reclaim events, and include timestamps:</dt> 
<dd># <b>drsnoop -T</b></dd> 
<dt>Show UID:</dt> 
<dd># <b>drsnoop -U</b></dd> 
<dt>Trace PID 181 only:</dt> 
<dd># <b>drsnoop -p 181</b></dd> 
<dt>Trace UID 1000 only:</dt> 
<dd># <b>drsnoop -u 1000</b></dd> 
<dt>Trace all direct reclaim events from processes where its name partially match-</dt> 
<dd>es 'mond': # <b>drnsnoop -n mond</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of the call, in seconds.</dd> 
<dt>UID</dt> 
<dd>User ID</dd> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>TID</dt> 
<dd>Thread ID</dd> 
<dt>COMM</dt> 
<dd>Process name</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel direct reclaim tracepoints and prints output for each event. As the rate of this is generally expected to be low (&lt; 1000/s), the overhead is also expected to be negligible.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Wenbo Zhang</p>
