---
title: "procinfo(8)"
name: "procinfo"
section: "8"
letter: "p"
url: "/docs/linux/man/8-procinfo/"
description: "procinfo – display system statistics gathered from /proc"
---

<p>procinfo – display system statistics gathered from /proc</p>
 <h2>SYNOPSIS</h2>
<pre><code>procinfo [ -fdDSbrhv ] [ -nN ]</code></pre><h2>DESCRIPTION</h2>
<p><b>procinfo</b> gathers some system data from the <b>/proc</b> directory and prints it nicely formatted on the standard output device.</p>
<p>The meanings of the fields are as follows:</p>

<dl> 
<dt><b>Memory:</b></dt> 
<dd>See the man page for <b><a href="/docs/linux/man/1-free/">free</a>(1)</b>  </dd> 
<dt><b>Bootup:</b></dt> 
<dd>The time the system was booted.  </dd> 
<dt><b>Load average:</b></dt> 
<dd>The average number of jobs running, followed by the number of runnable processes and the total number of processes, followed by the PID of the last process run. The pid of the last running process will probably always be procinfo's PID.  </dd> 
<dt><b>user:</b></dt> 
<dd>The amount of time spent running jobs in user space.  </dd> 
<dt><b>nice:</b></dt> 
<dd>The amount of time spent running niced jobs in user space.  </dd> 
<dt><b>system:</b></dt> 
<dd>The amount of time spent running in kernel space. <b>Note:</b> the time spent servicing interrupts is not counted by the kernel (and nothing that <b>procinfo</b> can do about it).  </dd> 
<dt><b>idle:</b></dt> 
<dd>The amount of time spent doing nothing.  </dd> 
<dt><b>uptime:</b></dt> 
<dd>The time that the system has been up. The above four should more or less add up to this one.  </dd> 
<dt><b>page in:</b></dt> 
<dd>The number of disk blocks paged into core from disk. 1 block is equal to 1 kiB.  </dd> 
<dt><b>page out:</b></dt> 
<dd>The number of disk blocks paged out of core to disk. This includes regular disk-writes.  </dd> 
<dt><b>swap in:</b></dt> 
<dd>The number of memory pages paged in from swap.  </dd> 
<dt><b>swap out:</b></dt> 
<dd>The number of memory pages paged out to swap.  </dd> 
<dt><b>context:</b></dt> 
<dd>The number of context switches, either since bootup or per interval.  </dd> 
<dt><b>Disk stats</b><i>(hda, hdb, sda, sdb):</i></dt> 
<dd>The number of reads and writes made to disks, whether CD-ROM, hard-drive, or USB. Shows all disks if they either are an hdX or sdX, or if they have a non-zero read/write count.  </dd> 
<dt><b>Interrupts:</b></dt> 
<dd>Number of interrupts serviced since boot, or per interval, listed per IRQ.  </dd>
</dl> <h2>OPTIONS</h2>

<dl> 
<dt><b>-n</b><i>N</i></dt> 
<dd>Pause N second between updates. This option implies <b>-f. It may contain a decimal point.</b> The default is 5 seconds. When run by root with a pause of 0 seconds, the program will run at the highest possible priority level.  </dd> 
<dt><b>-d</b></dt> 
<dd>For memory, CPU times, paging, swapping, disk, context and interrupt stats, display values per second rather than totals. This option implies <b>-f.</b>  </dd> 
<dt><b>-D</b></dt> 
<dd>Same as <b>-d,</b> except that memory stats are displayed as totals.  </dd> 
<dt><b>-S</b></dt> 
<dd>When running with <b>-d</b> or <b>-D,</b> always show values per second, even when running with <b>-n N</b> with <b>N</b> greater than one second.  </dd> 
<dt><b>-b</b></dt> 
<dd>Display numbers of bytes rather than number of I/O requests.  </dd> 
<dt><b>-r</b></dt> 
<dd>This option adds an extra line to the memory info showing 'real' free memory, just as <a href="/docs/linux/man/1-free/">free</a>(1) does. The numbers produced assume that Buffers and Cache are disposable.  </dd> 
<dt><b>-H</b></dt> 
<dd>Displays memory stats in 'Human' (base 1024) numbers (KiB, MiB, GiB), instead of implied KBytes.  </dd> 
<dt><b>-h</b></dt> 
<dd>Print a brief help message.  </dd> 
<dt><b>-v</b></dt> 
<dd>Print version info.  </dd>
</dl> <h2>INTERACTIVE COMMANDS</h2>
<p>When running <b>procinfo</b> fullscreen, you can change its behaviour by pressing <i>d,</i> <i>D,</i> <i>S,</i> <i>r</i> and <i>b,</i> which toggle the flags that correspond to their same-named commandline-options. In addition you can press <i>q</i> which quits the program.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/proc</b></dt> 
<dd>The proc file system.  </dd>
</dl> <h2>BUGS</h2>
<p>All of these statistics are taken verbatim from the kernel, without any scaling. Any case where the kernel specifies that a particular field means something different from how it is documented in this man-page, the kernel always wins.</p>
<p>Some features of the original procinfo were elided, as they were considered non-useful, especially as many of them don't change anymore, and have better utilities for listing/displaying them.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-free/">free</a>(1), <a href="/docs/linux/man/1-uptime/">uptime</a>(1), <a href="/docs/linux/man/1-w/">w</a>(1), <a href="/docs/linux/man/8-init/">init</a>(8), <a href="/docs/linux/man/5-proc/">proc</a>(5).</p>
 <h2>AUTHOR</h2>
<p>Adam Schrotenboer &lt;adam@tabris.net&gt;</p>
