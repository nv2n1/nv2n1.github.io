---
title: "iotop-py(8)"
name: "iotop-py"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iotop-py/"
description: "iotop – simple top-like I/O monitor"
---

<p>iotop – simple top-like I/O monitor</p> <h2>SYNOPSIS</h2>
<pre><code>iotop [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>iotop watches I/O usage information output by the Linux kernel (requires 2.6.20 or later) and displays a table of current I/O usage by processes or threads on the system. At least the CONFIG_TASK_DELAY_ACCT, CONFIG_TASK_IO_ACCOUNTING, CONFIG_TASKSTATS and CONFIG_VM_EVENT_COUNTERS options need to be enabled in your Linux kernel build configuration and since Linux kernel 5.14, the kernel.task_delayacct sysctl enabled.</p>
<p>iotop displays columns for the I/O bandwidth read and written by each process/thread during the sampling period. It also displays the percentage of time the thread/process spent while swapping in and while waiting on I/O. For each process, its I/O priority (class/level) is shown.</p>
<p>In addition, the total I/O bandwidth read and written during the sampling period is displayed at the top of the interface. <b>Total DISK READ</b> and <b>Total DISK WRITE</b> values represent total read and write bandwidth between processes and kernel threads on the one side and kernel block device subsystem on the other. While <b>Current DISK READ</b> and <b>Current DISK WRITE</b> values represent corresponding bandwidths for current disk I/O between kernel block device subsystem and underlying hardware (HDD, SSD, etc.). Thus <b>Total</b> and <b>Current</b> values may not be equal at any given moment of time due to data caching and I/O operations reordering that take place inside Linux kernel.</p>
<p>Use the left and right arrows to change the sorting, r to reverse the sorting order, o to toggle the --only option, p to toggle the --processes option, a to toggle the --accumulated option, q to quit or i to change the priority of a thread or a process's thread(s). Any other key will force a refresh.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show the version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show usage information and exit</dd> 
<dt><b>-o</b>, <b>--only</b></dt> 
<dd>Only show processes or threads actually doing I/O, instead of showing all processes or threads. This can be dynamically toggled by pressing o.</dd> 
<dt><b>-b</b>, <b>--batch</b></dt> 
<dd>Turn on non-interactive mode. Useful for logging I/O usage over time.</dd> 
<dt><b>-n</b> NUM, <b>--iter</b>=<i>NUM</i></dt> 
<dd>Set the number of iterations before quitting (never quit by default). This is most useful in non-interactive mode.</dd> 
<dt><b>-d</b> SEC, <b>--delay</b>=<i>SEC</i></dt> 
<dd>Set the delay between iterations in seconds (1 second by default). Accepts non-integer values such as 1.1 seconds.</dd> 
<dt><b>-p</b> PID, <b>--pid</b>=<i>PID</i></dt> 
<dd>A list of processes/threads to monitor (all by default).</dd> 
<dt><b>-u</b> USER, <b>--user</b>=<i>USER</i></dt> 
<dd>A list of users to monitor (all by default)</dd> 
<dt><b>-P</b>, <b>--processes</b></dt> 
<dd>Only show processes. Normally iotop shows all threads.</dd> 
<dt><b>-a</b>, <b>--accumulated</b></dt> 
<dd>Show accumulated I/O instead of bandwidth. In this mode, iotop shows the amount of I/O processes have done since iotop started.</dd> 
<dt><b>-k</b>, <b>--kilobytes</b></dt> 
<dd>Use kilobytes instead of a human friendly unit. This mode is useful when scripting the batch mode of iotop. Instead of choosing the most appropriate unit iotop will display all sizes in kilobytes.</dd> 
<dt><b>-t</b>, <b>--time</b></dt> 
<dd>Add a timestamp on each line (implies --batch). Each line will be prefixed by the current time.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress some lines of header (implies --batch). This option can be specified up to three times to remove header lines.</dd> 
<dt><b>--no-help</b></dt> 
<dd>Suppress the keyboard shortcuts help display.</dd>
</dl> <dl> 
<dt><b>-q</b></dt> 
<dd>column names are only printed on the first iteration,</dd> 
<dt><b>-qq</b></dt> 
<dd>column names are never printed,</dd> 
<dt><b>-qqq</b></dt> 
<dd>the I/O summary is never printed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ionice/">ionice</a></b>(1), <b><a href="/docs/linux/man/1-top/">top</a></b>(1), <b>vmstat</b>(1), <b><a href="/docs/linux/man/1-atop/">atop</a></b>(1), <b><a href="/docs/linux/man/1-htop/">htop</a></b>(1)</p> <h2>AUTHOR</h2>
<p>iotop was written by Guillaume Chazarain.</p>
<p>This manual page was started by Paul Wise for the Debian project and is placed in the public domain.</p>
