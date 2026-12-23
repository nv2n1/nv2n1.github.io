---
title: "proc_pid_stat(5)"
name: "proc_pid_stat"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_stat/"
description: "/proc/pid/stat – status information"
---

<p>/proc/pid/stat – status information</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/stat</i></dt> 
<dd>Status information about the process. This is used by <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1). It is defined in the kernel source file <i>fs/proc/array.c</i>.</dd>
<dd>The fields, in order, with their proper <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3) format specifiers, are listed below. Whether or not certain of these fields display valid information is governed by a ptrace access mode <b>PTRACE_MODE_READ_FSCREDS</b> | <b>PTRACE_MODE_NOAUDIT</b> check (refer to <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2)). If the check denies access, then the field value is displayed as 0. The affected fields are indicated with the marking [PT].</dd></dl> <dl> 
<dt>(1) <i>pid</i> %d</dt> 
<dd>The process ID.</dd> 
<dt>(2) <i>comm</i> %s</dt> 
<dd>The filename of the executable, in parentheses. Strings longer than <b>TASK_COMM_LEN</b> (16) characters (including the terminating null byte) are silently truncated. This is visible whether or not the executable is swapped out.</dd> 
<dt>(3) <i>state</i> %c</dt> 
<dd>One of the following characters, indicating process state:</dd>
</dl> <dl> 
<dt>R</dt> 
<dd>Running</dd> 
<dt>S</dt> 
<dd>Sleeping in an interruptible wait</dd> 
<dt>D</dt> 
<dd>Waiting in uninterruptible disk sleep</dd> 
<dt>Z</dt> 
<dd>Zombie</dd> 
<dt>T</dt> 
<dd>Stopped (on a signal) or (before Linux 2.6.33) trace stopped</dd> 
<dt>t</dt> 
<dd>Tracing stop (Linux 2.6.33 onward)</dd> 
<dt>W</dt> 
<dd>Paging (only before Linux 2.6.0)</dd> 
<dt>X</dt> 
<dd>Dead (from Linux 2.6.0 onward)</dd> 
<dt>x</dt> 
<dd>Dead (Linux 2.6.33 to 3.13 only)</dd> 
<dt>K</dt> 
<dd>Wakekill (Linux 2.6.33 to 3.13 only)</dd> 
<dt>W</dt> 
<dd>Waking (Linux 2.6.33 to 3.13 only)</dd> 
<dt>P</dt> 
<dd>Parked (Linux 3.9 to 3.13 only)</dd> 
<dt>I</dt> 
<dd>Idle (Linux 4.14 onward)</dd>
</dl> <dl> 
<dt>(4) <i>ppid</i> %d</dt> 
<dd>The PID of the parent of this process.</dd> 
<dt>(5) <i>pgrp</i> %d</dt> 
<dd>The process group ID of the process.</dd> 
<dt>(6) <i>session</i> %d</dt> 
<dd>The session ID of the process.</dd> 
<dt>(7) <i>tty_nr</i> %d</dt> 
<dd>The controlling terminal of the process. (The minor device number is contained in the combination of bits 31 to 20 and 7 to 0; the major device number is in bits 15 to 8.)</dd> 
<dt>(8) <i>tpgid</i> %d</dt> 
<dd>The ID of the foreground process group of the controlling terminal of the process.</dd> 
<dt>(9) <i>flags</i> %u</dt> 
<dd>The kernel flags word of the process. For bit meanings, see the PF_* defines in the Linux kernel source file <i>include/linux/sched.h</i>. Details depend on the kernel version.</dd>
<dd>The format for this field was %lu before Linux 2.6.</dd></dl>
<dl> 
<dt>(10) <i>minflt</i> %lu</dt> 
<dd>The number of minor faults the process has made which have not required loading a memory page from disk.</dd> 
<dt>(11) <i>cminflt</i> %lu</dt> 
<dd>The number of minor faults that the process's waited-for children have made.</dd> 
<dt>(12) <i>majflt</i> %lu</dt> 
<dd>The number of major faults the process has made which have required loading a memory page from disk.</dd> 
<dt>(13) <i>cmajflt</i> %lu</dt> 
<dd>The number of major faults that the process's waited-for children have made.</dd> 
<dt>(14) <i>utime</i> %lu</dt> 
<dd>Amount of time that this process has been scheduled in user mode, measured in clock ticks (divide by <i>sysconf(_SC_CLK_TCK)</i>). This includes guest time, <i>guest_time</i> (time spent running a virtual CPU, see below), so that applications that are not aware of the guest time field do not lose that time from their calculations.</dd> 
<dt>(15) <i>stime</i> %lu</dt> 
<dd>Amount of time that this process has been scheduled in kernel mode, measured in clock ticks (divide by <i>sysconf(_SC_CLK_TCK)</i>).</dd> 
<dt>(16) <i>cutime</i> %ld</dt> 
<dd>Amount of time that this process's waited-for children have been scheduled in user mode, measured in clock ticks (divide by <i>sysconf(_SC_CLK_TCK)</i>). (See also <b><a href="/docs/linux/man/2-times/">times</a></b>(2).) This includes guest time, <i>cguest_time</i> (time spent running a virtual CPU, see below).</dd> 
<dt>(17) <i>cstime</i> %ld</dt> 
<dd>Amount of time that this process's waited-for children have been scheduled in kernel mode, measured in clock ticks (divide by <i>sysconf(_SC_CLK_TCK)</i>).</dd> 
<dt>(18) <i>priority</i> %ld</dt> 
<dd>(Explanation for Linux 2.6) For processes running a real-time scheduling policy (<i>policy</i> below; see <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2)), this is the negated scheduling priority, minus one; that is, a number in the range -2 to -100, corresponding to real-time priorities 1 to 99. For processes running under a non-real-time scheduling policy, this is the raw nice value (<b><a href="/docs/linux/man/2-setpriority/">setpriority</a></b>(2)) as represented in the kernel. The kernel stores nice values as numbers in the range 0 (high) to 39 (low), corresponding to the user-visible nice range of -20 to 19.</dd>
<dd>Before Linux 2.6, this was a scaled value based on the scheduler weighting given to this process.</dd></dl>
<dl> 
<dt>(19) <i>nice</i> %ld</dt> 
<dd>The nice value (see <b><a href="/docs/linux/man/2-setpriority/">setpriority</a></b>(2)), a value in the range 19 (low priority) to -20 (high priority).</dd> 
<dt>(20) <i>num_threads</i> %ld</dt> 
<dd>Number of threads in this process (since Linux 2.6). Before Linux 2.6, this field was hard coded to 0 as a placeholder for an earlier removed field.</dd> 
<dt>(21) <i>itrealvalue</i> %ld</dt> 
<dd>The time in jiffies before the next <b>SIGALRM</b> is sent to the process due to an interval timer. Since Linux 2.6.17, this field is no longer maintained, and is hard coded as 0.</dd> 
<dt>(22) <i>starttime</i> %llu</dt> 
<dd>The time the process started after system boot. Before Linux 2.6, this value was expressed in jiffies. Since Linux 2.6, the value is expressed in clock ticks (divide by <i>sysconf(_SC_CLK_TCK)</i>).</dd>
<dd>The format for this field was %lu before Linux 2.6.</dd></dl>
<dl> 
<dt>(23) <i>vsize</i> %lu</dt> 
<dd>Virtual memory size in bytes.</dd> 
<dt>(24) <i>rss</i> %ld</dt> 
<dd>Resident Set Size: number of pages the process has in real memory. This is just the pages which count toward text, data, or stack space. This does not include pages which have not been demand-loaded in, or which are swapped out. This value is inaccurate; see <i>/proc/</i>pid<i>/statm</i> below.</dd> 
<dt>(25) <i>rsslim</i> %lu</dt> 
<dd>Current soft limit in bytes on the rss of the process; see the description of <b>RLIMIT_RSS</b> in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2).</dd> 
<dt>(26) <i>startcode</i> %lu [PT]</dt> 
<dd>The address above which program text can run.</dd> 
<dt>(27) <i>endcode</i> %lu [PT]</dt> 
<dd>The address below which program text can run.</dd> 
<dt>(28) <i>startstack</i>%lu [PT]</dt> 
<dd>The address of the start (i.e., bottom) of the stack.</dd> 
<dt>(29) <i>kstkesp</i> %lu [PT]</dt> 
<dd>The current value of ESP (stack pointer), as found in the kernel stack page for the process.</dd> 
<dt>(30) <i>kstkeip</i> %lu [PT]</dt> 
<dd>The current EIP (instruction pointer).</dd> 
<dt>(31) <i>signal</i> %lu</dt> 
<dd>The bitmap of pending signals, displayed as a decimal number. Obsolete, because it does not provide information on real-time signals; use <i>/proc/</i>pid<i>/status</i> instead.</dd> 
<dt>(32) <i>blocked</i> %lu</dt> 
<dd>The bitmap of blocked signals, displayed as a decimal number. Obsolete, because it does not provide information on real-time signals; use <i>/proc/</i>pid<i>/status</i> instead.</dd> 
<dt>(33) <i>sigignore</i> %lu</dt> 
<dd>The bitmap of ignored signals, displayed as a decimal number. Obsolete, because it does not provide information on real-time signals; use <i>/proc/</i>pid<i>/status</i> instead.</dd> 
<dt>(34) <i>sigcatch</i> %lu</dt> 
<dd>The bitmap of caught signals, displayed as a decimal number. Obsolete, because it does not provide information on real-time signals; use <i>/proc/</i>pid<i>/status</i> instead.</dd> 
<dt>(35) <i>wchan</i> %lu [PT]</dt> 
<dd>This is the &quot;channel&quot; in which the process is waiting. It is the address of a location in the kernel where the process is sleeping. The corresponding symbolic name can be found in <i>/proc/</i>pid<i>/wchan</i>.</dd> 
<dt>(36) <i>nswap</i> %lu</dt> 
<dd>Number of pages swapped (not maintained).</dd> 
<dt>(37) <i>cnswap</i> %lu</dt> 
<dd>Cumulative nswap for child processes (not maintained).</dd> 
<dt>(38) <i>exit_signal</i> %d (since Linux 2.1.22)</dt> 
<dd>Signal to be sent to parent when we die.</dd> 
<dt>(39) <i>processor</i> %d (since Linux 2.2.8)</dt> 
<dd>CPU number last executed on.</dd> 
<dt>(40) <i>rt_priority</i> %u (since Linux 2.5.19)</dt> 
<dd>Real-time scheduling priority, a number in the range 1 to 99 for processes scheduled under a real-time policy, or 0, for non-real-time processes (see <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2)).</dd> 
<dt>(41) <i>policy</i> %u (since Linux 2.5.19)</dt> 
<dd>Scheduling policy (see <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2)). Decode using the SCHED_* constants in <i>linux/sched.h</i>.</dd>
<dd>The format for this field was %lu before Linux 2.6.22.</dd></dl>
<dl> 
<dt>(42) <i>delayacct_blkio_ticks</i> %llu (since Linux 2.6.18)</dt> 
<dd>Aggregated block I/O delays, measured in clock ticks (centiseconds).</dd> 
<dt>(43) <i>guest_time</i> %lu (since Linux 2.6.24)</dt> 
<dd>Guest time of the process (time spent running a virtual CPU for a guest operating system), measured in clock ticks (divide by <i>sysconf(_SC_CLK_TCK)</i>).</dd> 
<dt>(44) <i>cguest_time</i> %ld (since Linux 2.6.24)</dt> 
<dd>Guest time of the process's children, measured in clock ticks (divide by <i>sysconf(_SC_CLK_TCK)</i>).</dd> 
<dt>(45) <i>start_data</i> %lu (since Linux 3.3) [PT]</dt> 
<dd>Address above which program initialized and uninitialized (BSS) data are placed.</dd> 
<dt>(46) <i>end_data</i> %lu (since Linux 3.3) [PT]</dt> 
<dd>Address below which program initialized and uninitialized (BSS) data are placed.</dd> 
<dt>(47) <i>start_brk</i> %lu (since Linux 3.3) [PT]</dt> 
<dd>Address above which program heap can be expanded with <b><a href="/docs/linux/man/2-brk/">brk</a></b>(2).</dd> 
<dt>(48) <i>arg_start</i> %lu (since Linux 3.5) [PT]</dt> 
<dd>Address above which program command-line arguments (<i>argv</i>) are placed.</dd> 
<dt>(49) <i>arg_end</i> %lu (since Linux 3.5) [PT]</dt> 
<dd>Address below program command-line arguments (<i>argv</i>) are placed.</dd> 
<dt>(50) <i>env_start</i> %lu (since Linux 3.5) [PT]</dt> 
<dd>Address above which program environment is placed.</dd> 
<dt>(51) <i>env_end</i> %lu (since Linux 3.5) [PT]</dt> 
<dd>Address below which program environment is placed.</dd> 
<dt>(52) <i>exit_code</i> %d (since Linux 3.5) [PT]</dt> 
<dd>The thread's exit status in the form reported by <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b>proc_pid_status</b>(5)</p>
