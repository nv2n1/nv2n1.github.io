---
title: "proc_stat(5)"
name: "proc_stat"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_stat/"
description: "/proc/stat – kernel system statistics"
---

<p>/proc/stat – kernel system statistics</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/stat</i></dt> 
<dd>kernel/system statistics. Varies with architecture. Common entries include:</dd>
</dl> <dl> 
<dt><i>cpu 10132153 290696 3084719 46828483 16683 0 25195 0 175628 0</i></dt> 
 
<dt><i>cpu0 1393280 32966 572056 13343292 6130 0 17875 0 23933 0</i></dt> 
<dd>The amount of time, measured in units of USER_HZ (1/100ths of a second on most architectures, use <i>sysconf(_SC_CLK_TCK)</i> to obtain the right value), that the system (&quot;cpu&quot; line) or the specific CPU (&quot;cpu<i>N</i>&quot; line) spent in various states:</dd>
</dl> <dl> 
<dt><i>user</i></dt> 
<dd>(1) Time spent in user mode.</dd> 
<dt><i>nice</i></dt> 
<dd>(2) Time spent in user mode with low priority (nice).</dd> 
<dt><i>system</i></dt> 
<dd>(3) Time spent in system mode.</dd> 
<dt><i>idle</i></dt> 
<dd>(4) Time spent in the idle task. This value should be USER_HZ times the second entry in the <i>/proc/uptime</i> pseudo-file.</dd> 
<dt><i>iowait</i> (since Linux 2.5.41)</dt> 
<dd>(5) Time waiting for I/O to complete. This value is not reliable, for the following reasons:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The CPU will not wait for I/O to complete; iowait is the time that a task is waiting for I/O to complete. When a CPU goes into idle state for outstanding task I/O, another task will be scheduled on this CPU.</dd> 
<dt>•</dt> 
<dd>On a multi-core CPU, the task waiting for I/O to complete is not running on any CPU, so the iowait of each CPU is difficult to calculate.</dd> 
<dt>•</dt> 
<dd>The value in this field may <i>decrease</i> in certain conditions.</dd>
</dl> <dl> 
<dt><i>irq</i> (since Linux 2.6.0)</dt> 
<dd>(6) Time servicing interrupts.</dd> 
<dt><i>softirq</i> (since Linux 2.6.0)</dt> 
<dd>(7) Time servicing softirqs.</dd> 
<dt><i>steal</i> (since Linux 2.6.11)</dt> 
<dd>(8) Stolen time, which is the time spent in other operating systems when running in a virtualized environment</dd> 
<dt><i>guest</i> (since Linux 2.6.24)</dt> 
<dd>(9) Time spent running a virtual CPU for guest operating systems under the control of the Linux kernel.</dd> 
<dt><i>guest_nice</i> (since Linux 2.6.33)</dt> 
<dd>(10) Time spent running a niced guest (virtual CPU for guest operating systems under the control of the Linux kernel).</dd>
</dl> <dl> 
<dt><i>page 5741 1808</i></dt> 
<dd>The number of pages the system paged in and the number that were paged out (from disk).</dd> 
<dt><i>swap 1 0</i></dt> 
<dd>The number of swap pages that have been brought in and out.</dd> 
<dt><i>intr 1462898</i></dt> 
<dd>This line shows counts of interrupts serviced since boot time, for each of the possible system interrupts. The first column is the total of all interrupts serviced including unnumbered architecture specific interrupts; each subsequent column is the total for that particular numbered interrupt. Unnumbered interrupts are not shown, only summed into the total.</dd> 
<dt><i>disk_io: (2,0):(31,30,5764,1,2) (3,0):</i>...</dt> 
<dd>(major,disk_idx):(noinfo, read_io_ops, blks_read, write_io_ops, blks_written) <br/> (Linux 2.4 only)</dd> 
<dt><i>ctxt 115315</i></dt> 
<dd>The number of context switches that the system underwent.</dd> 
<dt><i>btime 769041601</i></dt> 
<dd>boot time, in seconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC).</dd> 
<dt><i>processes 86031</i></dt> 
<dd>Number of forks since boot.</dd> 
<dt><i>procs_running 6</i></dt> 
<dd>Number of processes in runnable state. (Linux 2.5.45 onward.)</dd> 
<dt><i>procs_blocked 2</i></dt> 
<dd>Number of processes blocked waiting for I/O to complete. (Linux 2.5.45 onward.)</dd> 
<dt><i>softirq 229245889 94 60001584 13619 5175704 2471304 28 51212741 59130143 0 51240672</i></dt> 
<dd>This line shows the number of softirq for all CPUs. The first column is the total of all softirqs and each subsequent column is the total for particular softirq. (Linux 2.6.31 onward.)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
