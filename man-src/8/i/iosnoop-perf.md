---
title: "iosnoop-perf(8)"
name: "iosnoop-perf"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iosnoop-perf/"
description: "iosnoop – trace block I/O events as they occur. Uses Linux ftrace."
---

<p>iosnoop – trace block I/O events as they occur. Uses Linux ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>iosnoop [-hQst] [-d device] [-i iotype] [-p pid] [-n name] [duration]</code></pre><h2>DESCRIPTION</h2>
<p>iosnoop prints block device I/O events as they happen, with useful details such as PID, device, I/O type, block number, I/O size, and latency.</p>
<p>This traces disk I/O at the block device interface, using the block: tracepoints. This can help characterize the I/O requested for the storage devices and their resulting performance. I/O completions can also be studied event-by-event for debugging disk and controller I/O scheduling issues.</p>
<p>NOTE: Use of a duration buffers I/O, which reduces overheads, but this also introduces a limit to the number of I/O that will be captured. See the duration section in OPTIONS.</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>FTRACE CONFIG, and the tracepoints block:block_rq_insert, block:block_rq_issue, and block:block_rq_complete, which you may already have enabled and available on recent Linux kernels. And awk.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d device</dt> 
<dd>Only show I/O issued by this device. (eg, &quot;202,1&quot;). This matches the DEV column in the iosnoop output, and is filtered in-kernel.</dd> 
<dt>-i iotype</dt> 
<dd>Only show I/O issued that matches this I/O type. This matches the TYPE column in the iosnoop output, and wildcards (&quot;*&quot;) can be used at the beginning or end (only). Eg, &quot;*R*&quot; matches all reads. This is filtered in-kernel.</dd> 
<dt>-p PID</dt> 
<dd>Only show I/O issued by this PID. This filters in-kernel. Note that I/O may be issued indirectly; for example, as the result of a memory allocation, causing dirty buffers (maybe from another PID) to be written to storage. <p>With the -Q option, the identified PID is more accurate, however, LATms now includes queueing time (see the -Q option).</p> </dd> 
<dt>-n name</dt> 
<dd>Only show I/O issued by processes with this name. Partial strings and regular expressions are allowed. This is a post-filter, so all I/O is traced and then filtered in user space. As with PID, this includes indirectly issued I/O, and -Q can be used to improve accuracy (see the -Q option).</dd> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-Q</dt> 
<dd>Use block I/O queue insertion as the start tracepoint (block:block_rq_insert), instead of block I/O issue (block:block_rq_issue). This makes the following changes: COMM and PID are more likely to identify the origin process, as are -p PID and -n name; STARTs shows queue insert; and LATms shows I/O time including time spent on the block I/O queue.</dd> 
<dt>-s</dt> 
<dd>Include a column for the start time (issue time) of the I/O, in seconds. If the -Q option is used, this is the time the I/O is inserted on the block I/O queue.</dd> 
<dt>-t</dt> 
<dd>Include a column for the completion time of the I/O, in seconds.</dd> 
<dt>duration</dt> 
<dd>Set the duration of tracing, in seconds. Trace output will be buffered and printed at the end. This also reduces overheads by buffering in-kernel, instead of printing events as they occur. <p>The ftrace buffer has a fixed size per-CPU (see /sys/kernel/debug/tracing/buffer_size_kb). If you think events are missing, try increasing that size (the bufsize_kb setting in iosnoop). With the default setting (4 Mbytes), I'd expect this to happen around 50k I/O.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Default output, print I/O activity as it occurs:</dt> 
<dd># <b>iosnoop</b></dd> 
<dt>Buffer for 5 seconds (lower overhead) and write to a file:</dt> 
<dd># <b>iosnoop 5 &gt; outfile</b></dd> 
<dt>Trace based on block I/O queue insertion, showing queueing time:</dt> 
<dd># <b>iosnoop -Q</b></dd> 
<dt>Trace reads only:</dt> 
<dd># <b>iosnoop -i '*R*'</b></dd> 
<dt>Trace I/O issued to device 202,1 only:</dt> 
<dd># <b>iosnoop -d 202,1</b></dd> 
<dt>Include I/O start and completion timestamps:</dt> 
<dd># <b>iosnoop -ts</b></dd> 
<dt>Include I/O queueing and completion timestamps:</dt> 
<dd># <b>iosnop -Qts</b></dd> 
<dt>Trace I/O issued when PID 181 was on-CPU only:</dt> 
<dd># <b>iosnoop -p 181</b></dd> 
<dt>Trace I/O queued when PID 181 was on-CPU (more accurate), and include queue time:</dt> 
<dd># <b>iosnoop -Qp 181</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>COMM</dt> 
<dd>Process name (command) for the PID that was on-CPU when the I/O was issued, or inserted if -Q is used. See PID. This column is truncated to 12 characters.</dd> 
<dt>PID</dt> 
<dd>Process ID which was on-CPU when the I/O was issued, or inserted if -Q is used. This will usually be the process directly requesting I/O, however, it may also include indirect I/O. For example, a memory allocation by this PID which causes dirty memory from another PID to be flushed to disk.</dd> 
<dt>TYPE</dt> 
<dd>Type of I/O. R=read, W=write, M=metadata, S=sync, A=readahead, F=flush or FUA (force unit access), D=discard, E=secure, N=null (not RWFD).</dd> 
<dt>DEV</dt> 
<dd>Storage device ID.</dd> 
<dt>BLOCK</dt> 
<dd>Disk block for the operation (location, relative to this device).</dd> 
<dt>BYTES</dt> 
<dd>Size of the I/O, in bytes.</dd> 
<dt>LATms</dt> 
<dd>Latency (time) for the I/O, in milliseconds.</dd>
</dl> <h2>OVERHEAD</h2>
<p>By default, iosnoop works without buffering, printing I/O events as they happen (uses trace_pipe), context switching and consuming CPU to do so. This has a limit of about 10,000 IOPS (depending on your platform), at which point iosnoop will be consuming 1 CPU. The duration mode uses buffering, and can handle much higher IOPS rates, however, the buffer has a limit of about 50,000 I/O, after which events will be dropped. You can tune this with bufsize_kb, which is per-CPU. Also note that the &quot;-n&quot; option is currently post-filtered, so all events are traced.</p>
<p>The overhead may be acceptable in many situations. If it isn't, this tool can be reimplemented in C, or using a different tracer (eg, perf_events, SystemTap, ktap.)</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection.</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>iolatency(8), <a href="/docs/linux/man/1-iostat/">iostat</a>(1), <a href="/docs/linux/man/8-lsblk/">lsblk</a>(8)</p>
