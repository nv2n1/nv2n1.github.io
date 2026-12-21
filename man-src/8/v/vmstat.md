---
title: "vmstat(8)"
name: "vmstat"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vmstat/"
description: "vmstat – Report virtual memory statistics"
---

<p>vmstat – Report virtual memory statistics</p> <h2>SYNOPSIS</h2>
<pre><code>vmstat [option ...] [delay
  [count]]</code></pre><h2>DESCRIPTION</h2>
<p><b>vmstat</b> reports information about processes, memory, paging, block IO, traps, disks and cpu activity.</p>
<p>The first report produced gives averages since the last reboot. Additional reports give information on a sampling period of length <i>delay</i>. The process and memory reports are instantaneous in either case.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>delay</i></dt> 
<dd>The <i>delay</i> between updates in seconds. If no <i>delay</i> is specified, only one report is printed with the average values since boot.</dd> 
<dt><i>count</i></dt> 
<dd>Number of updates. In absence of <i>count</i>, when <i>delay</i> is defined, default is infinite.</dd> 
<dt><b>-a</b>, <b>--active</b></dt> 
<dd>Display active and inactive memory, given a 2.5.41 kernel or better.</dd> 
<dt><b>-f</b>, <b>--forks</b></dt> 
<dd>The <b>-f</b> switch displays the number of forks since boot. This includes the fork, vfork, and clone system calls, and is equivalent to the total number of tasks created. Each process is represented by one or more tasks, depending on thread usage. This display does not repeat.</dd> 
<dt><b>-m</b>, <b>--slabs</b></dt> 
<dd>Displays slabinfo.</dd> 
<dt><b>-n</b>, <b>--one-header</b></dt> 
<dd>Display the header only once rather than periodically.</dd> 
<dt><b>-s</b>, <b>--stats</b></dt> 
<dd>Displays a table of various event counters and memory statistics. This display does not repeat.</dd> 
<dt><b>-d</b>, <b>--disk</b></dt> 
<dd>Report disk statistics (2.5.70 or above required).</dd> 
<dt><b>-D</b>, <b>--disk-sum</b></dt> 
<dd>Report some summary statistics about disk activity.</dd> 
<dt><b>-p</b>, <b>--partition</b> <i>device</i></dt> 
<dd>Detailed statistics about partition (2.5.70 or above required).</dd> 
<dt><b>-S</b>, <b>--unit</b> <i>character</i></dt> 
<dd>Switches outputs between 1000 (<i>k</i>), 1024 (<i>K</i>), 1000000 (<i>m</i>), or 1048576 (<i>M</i>) bytes. Note this does not change the block (bi/bo) fields.</dd> 
<dt><b>-t</b>, <b>--timestamp</b></dt> 
<dd>Append timestamp to each line</dd> 
<dt><b>-w</b>, <b>--wide</b></dt> 
<dd>Wide output mode (useful for systems with higher amount of memory, where the default output mode suffers from unwanted column breakage). The output is wider than 80 characters per line.</dd> 
<dt><b>-y</b>, <b>--no-first</b></dt> 
<dd>Omits first report with statistics since system boot.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit.</dd>
</dl> <h2>FIELD DESCRIPTION FOR VM MODE</h2> <h3>Procs</h3>
<pre>r: The number of runnable processes (running or waiting for run time).
b: The number of processes blocked waiting for I/O to complete.</pre> <h3>Memory</h3>
<p>These are affected by the <b>--unit</b> option.</p>
<pre>swpd: the amount of swap memory used.
free: the amount of idle memory.
buff: the amount of memory used as buffers.
cache: the amount of memory used as cache.
inact: the amount of inactive memory.  (<b>-a</b> option)
active: the amount of active memory.  (<b>-a</b> option)</pre> <h3>Swap</h3>
<p>These are affected by the <b>--unit</b> option.</p>
<pre>si: Amount of memory swapped in from disk (/s).
so: Amount of memory swapped to disk (/s).</pre> <h3>IO</h3>
<pre>bi: Kibibyte received from a block device (KiB/s).
bo: Kibibyte sent to a block device (KiB/s).</pre> <h3>System</h3>
<pre>in: The number of interrupts per second, including the clock.
cs: The number of context switches per second.</pre> <h3>CPU</h3>
<p>These are percentages of total CPU time.</p>
<pre>us: Time spent running non-kernel code.  (user time, including nice time)
sy: Time spent running kernel code.  (system time)
id: Time spent idle.  Prior to Linux 2.5.41, this includes IO-wait time.
wa: Time spent waiting for IO.  Prior to Linux 2.5.41, included in idle.
st: Time stolen from a virtual machine.  Prior to Linux 2.6.11, unknown.
gu: Time spent running KVM guest code (guest time, including guest nice).</pre> <h2>FIELD DESCRIPTION FOR DISK MODE</h2> <h3>Reads</h3>
<pre>total: Total reads completed successfully
merged: grouped reads (resulting in one I/O)
sectors: Sectors read successfully
ms: milliseconds spent reading</pre> <h3>Writes</h3>
<pre>total: Total writes completed successfully
merged: grouped writes (resulting in one I/O)
sectors: Sectors written successfully
ms: milliseconds spent writing</pre> <h3>IO</h3>
<pre>cur: I/O in progress
s: seconds spent for I/O</pre> <h2>FIELD DESCRIPTION FOR DISK PARTITION MODE</h2>
<pre>reads: Total number of reads issued to this partition
read sectors: Total read sectors for partition
writes : Total number of writes issued to this partition
requested writes: Total number of write requests made for partition</pre> <h2>FIELD DESCRIPTION FOR SLAB MODE</h2>
<p>Slab mode shows statistics per slab, for more information about this information see <b><a href="/docs/linux/man/5-slabinfo/">slabinfo</a></b>(5)</p>

<pre>cache: Cache name
num: Number of currently active objects
total: Total number of available objects
size: Size of each object
pages: Number of pages with at least one active object</pre> <h2>NOTES</h2>
<p><b>vmstat</b> requires read access to files under <i>/proc</i>. The <b>-m</b> requires read access to <i>/proc/slabinfo</i> which may not be available to standard users. Mount options for <i>/proc</i> such as <i>subset=pid</i> may also impact what is visible.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-free/">free</a></b>(1), <b><a href="/docs/linux/man/1-iostat/">iostat</a></b>(1), <b><a href="/docs/linux/man/1-mpstat/">mpstat</a></b>(1), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-sar/">sar</a></b>(1), <b><a href="/docs/linux/man/1-top/">top</a></b>(1), <b><a href="/docs/linux/man/5-slabinfo/">slabinfo</a></b>(5)</p> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="mailto:procps@freelists.org">procps@freelists.org</a>.</p>
