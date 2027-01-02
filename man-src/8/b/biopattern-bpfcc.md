---
title: "biopattern-bpfcc(8)"
name: "biopattern-bpfcc"
section: "8"
letter: "b"
url: "/docs/linux/man/8-biopattern-bpfcc/"
description: "biopattern – Identify random/sequential disk access patterns."
---

<p>biopattern – Identify random/sequential disk access patterns.</p> <h2>SYNOPSIS</h2>
<pre><code>biopattern [-h] [-d DISK] [interval] [count]</code></pre><h2>DESCRIPTION</h2>
<p>This traces block device I/O (disk I/O), and prints ratio of random/sequential I/O for each disk or the specified disk either on Ctrl-C, or after a given interval in seconds.</p>
<p>This works by tracing kernel tracepoint block:block_rq_complete.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Show help message and exit.</dd> 
<dt>-d</dt> 
<dd>Trace this disk only.</dd> 
<dt>interval</dt> 
<dd>Print output every interval seconds, if any.</dd> 
<dt>count</dt> 
<dd>Number of interval summaries.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace access patterns of all disks, and print a summary on Ctrl-C:</dt> 
<dd># <b>biopattern</b></dd> 
<dt>Trace disk sdb only:</dt> 
<dd># <b>biopattern -d sdb</b></dd> 
<dt>Print 1 second summaries, 10 times:</dt> 
<dd># <b>biopattern 1 10</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the output, in HH:MM:SS format.</dd> 
<dt>DISK</dt> 
<dd>Disk device name.</dd> 
<dt>%RND</dt> 
<dd>Ratio of random I/O.</dd> 
<dt>%SEQ</dt> 
<dd>Ratio of sequential I/O.</dd> 
<dt>COUNT</dt> 
<dd>Number of I/O during the interval.</dd> 
<dt>KBYTES</dt> 
<dd>Total Kbytes for these I/O, during the interval.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Since block device I/O usually has a relatively low frequency (&lt; 10,000/s), the overhead for this tool is expected to be low or negligible. For high IOPS storage systems, test and quantify before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Rocky Xing</p> <h2>SEE ALSO</h2>
<p>biosnoop(8), biolatency(8), <a href="/docs/linux/man/1-iostat/">iostat</a>(1)</p>
