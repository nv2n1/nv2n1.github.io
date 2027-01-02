---
title: "btrfsslower-bpfcc(8)"
name: "btrfsslower-bpfcc"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfsslower-bpfcc/"
description: "btrfsslower – Trace slow btrfs file operations, with per-event details."
---

<p>btrfsslower – Trace slow btrfs file operations, with per-event details.</p> <h2>SYNOPSIS</h2>
<pre><code>btrfsslower [-h] [-j] [-p PID] [min_ms] [-d DURATION]</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces common btrfs file operations: reads, writes, opens, and syncs. It measures the time spent in these operations, and prints details for each that exceeded a threshold.</p>
<p>WARNING: See the OVERHEAD section.</p>
<p>By default, a minimum millisecond threshold of 10 is used. If a threshold of 0 is used, all events are printed (warning: verbose).</p>
<p>Since this works by tracing the btrfs_file_operations interface functions, it will need updating to match any changes to these functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<p>-p PID Trace this PID only.</p>
<dl> 
<dt>min_ms</dt> 
<dd>Minimum I/O latency (duration) to trace, in milliseconds. Default is 10 ms.</dd> 
<dt>-d DURATION</dt> 
<dd>Total duration of trace in seconds.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace synchronous file reads and writes slower than 10 ms:</dt> 
<dd># <b>btrfsslower</b></dd> 
<dt>Trace slower than 1 ms:</dt> 
<dd># <b>btrfsslower 1</b></dd> 
<dt>Trace slower than 1 ms, and output just the fields in parsable format (csv):</dt> 
<dd># <b>btrfsslower -j 1</b></dd> 
<dt>Trace all file reads and writes (warning: the output will be verbose):</dt> 
<dd># <b>btrfsslower 0</b></dd> 
<dt>Trace slower than 1 ms, for PID 181 only:</dt> 
<dd># <b>btrfsslower -p 181 1</b></dd> 
<dt>Trace for 10 seconds only:</dt> 
<dd># <b>btrfsslower -d 10</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of I/O completion since the first I/O seen, in seconds.</dd> 
<dt>COMM</dt> 
<dd>Process name.</dd> 
<dt>PID</dt> 
<dd>Process ID.</dd> 
<dt>T</dt> 
<dd>Type of operation. R == read, W == write, O == open, S == fsync.</dd> 
<dt>OFF_KB</dt> 
<dd>File offset for the I/O, in Kbytes.</dd> 
<dt>BYTES</dt> 
<dd>Size of I/O, in bytes.</dd> 
<dt>LAT(ms)</dt> 
<dd>Latency (duration) of I/O, measured from when it was issued by VFS to the filesystem, to when it completed. This time is inclusive of block device I/O, file system CPU cycles, file system locks, run queue latency, etc. It's a more accurate measure of the latency suffered by applications performing file system I/O, than to measure this down at the block device interface.</dd> 
<dt>FILENAME</dt> 
<dd>A cached kernel file name (comes from dentry-&gt;d_name.name).</dd> 
<dt>ENDTIME_us</dt> 
<dd>Completion timestamp, microseconds (-j only).</dd> 
<dt>OFFSET_b</dt> 
<dd>File offset, bytes (-j only).</dd> 
<dt>LATENCY_us</dt> 
<dd>Latency (duration) of the I/O, in microseconds (-j only).</dd>
</dl> <h2>OVERHEAD</h2>
<p>This adds low-overhead instrumentation to btrfs writes and fsyncs, as well as all system reads and opens (due to the current implementation of the btrfs_file_operations interface). Particularly, all reads and writes from the file system cache will incur extra overhead while tracing. Such reads and writes can be very frequent (depending on the workload; eg, 1M/sec), at which point the overhead of this tool may become noticeable. Measure and quantify before use. If this continues to be a problem, consider switching to a tool that prints in-kernel summaries only, such as btrfsdist(8).</p>
<p>Note that the overhead of this tool should be less than fileslower(8), as this tool targets btrfs functions only, and not all file read/write paths (which can include socket I/O).</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>btrfsdist(8), biosnoop(8), funccount(8), fileslower(8)</p>
