---
title: "dirtop-bpfcc(8)"
name: "dirtop-bpfcc"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dirtop-bpfcc/"
description: "dirtop – File reads and writes by directory. Top for directories."
---

<p>dirtop – File reads and writes by directory. Top for directories.</p> <h2>SYNOPSIS</h2>
<pre><code>dirtop -d directory1,directory2,... [-h] [-C] [-r MAXROWS] [-s {reads,writes,rbytes,wbytes}] [-p PID] [interval] [count]</code></pre><h2>DESCRIPTION</h2>
<p>This is top for directories.</p>
<p>This traces file reads and writes, and prints a per-directory summary every interval (by default, 1 second). By default the summary is sorted on the highest read throughput (Kbytes). Sorting order can be changed via -s option.</p>
<p>This uses in-kernel eBPF maps to store per process summaries for efficiency.</p>
<p>This script works by tracing the __vfs_read() and __vfs_write() functions using kernel dynamic tracing, which instruments explicit read and write calls. If files are read or written using another means (eg, via mmap()), then they will not be visible using this tool. Also, this tool will need updating to match any code changes to those vfs functions.</p>
<p>This should be useful for file system workload characterization when analyzing the performance of applications.</p>
<p>Note that tracing VFS level reads and writes can be a frequent activity, and this tool can begin to cost measurable overhead at high I/O rates.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Defines a list of directories, comma separated, to observe. Wildcards are allowed if between single bracket.</dd> 
<dt>-C</dt> 
<dd>Don't clear the screen.</dd> 
<dt>-r MAXROWS</dt> 
<dd>Maximum number of rows to print. Default is 20.</dd> 
<dt>-s {reads,writes,rbytes,wbytes}</dt> 
<dd>Sort column. Default is rbytes (read throughput).</dd> 
<dt>-p PID</dt> 
<dd>Trace this PID only.</dd> 
<dt>interval</dt> 
<dd>Interval between updates, seconds.</dd> 
<dt>count</dt> 
<dd>Number of interval summaries.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Summarize block device I/O by directory, 1 second screen refresh:</dt> 
<dd># <b>dirtop -d '/hdfs/uuid/*/yarn'</b></dd> 
<dt>Don't clear the screen, and top 8 rows only:</dt> 
<dd># <b>dirtop -d '/hdfs/uuid/*/yarn' -Cr 8</b></dd> 
<dt>5 second summaries, 10 times only:</dt> 
<dd># <b>dirtop -d '/hdfs/uuid/*/yarn' 5 10</b></dd> 
<dt>Report read &amp; write IOs generated in mutliple yarn and data directories:</dt> 
<dd># <b>dirtop -d '/hdfs/uuid/*/yarn,/hdfs/uuid/*/data'</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>loadavg:</dt> 
<dd>The contents of /proc/loadavg</dd> 
<dt>READS</dt> 
<dd>Count of reads during interval.</dd> 
<dt>WRITES</dt> 
<dd>Count of writes during interval.</dd> 
<dt>R_Kb</dt> 
<dd>Total read Kbytes during interval.</dd> 
<dt>W_Kb</dt> 
<dd>Total write Kbytes during interval.</dd> 
<dt>PATH</dt> 
<dd>The path were the IOs were accounted.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Depending on the frequency of application reads and writes, overhead can become significant, in the worst case slowing applications by over 50%. Hopefully for real world workloads the overhead is much less -- test before use. The reason for the high overhead is that VFS reads and writes can be a frequent event, and despite the eBPF overhead being very small per event, if you multiply this small overhead by a million events per second, it becomes a million times worse. Literally. You can gauge the number of reads and writes using the vfsstat(8) tool, also from bcc.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Erwan Velu</p> <h2>INSPIRATION</h2>
<p>filetop(8) by Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>vfsstat(8), vfscount(8), fileslower(8)</p>
