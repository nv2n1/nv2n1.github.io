---
title: "proc_pid_timers(5)"
name: "proc_pid_timers"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_pid_timers/"
description: "/proc/pid/timers – POSIX timers"
---

<p>/proc/pid/timers – POSIX timers</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/</i>pid<i>/timers</i> (since Linux 3.10)</dt> 
<dd>A list of the POSIX timers for this process. Each timer is listed with a line that starts with the string &quot;ID:&quot;. For example:</dd>
<dd><pre>ID: 1
signal: 60/00007fff86e452a8
notify: signal/pid.2634
ClockID: 0
ID: 0
signal: 60/00007fff86e452a8
notify: signal/pid.2634
ClockID: 1
    </pre> </dd> 
 
<dd>The lines shown for each timer have the following meanings:</dd></dl> <dl> 
<dt><i>ID</i></dt> 
<dd>The ID for this timer. This is not the same as the timer ID returned by <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2); rather, it is the same kernel-internal ID that is available via the <i>si_timerid</i> field of the <i>siginfo_t</i> structure (see <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2)).</dd> 
<dt><i>signal</i></dt> 
<dd>This is the signal number that this timer uses to deliver notifications followed by a slash, and then the <i>sigev_value</i> value supplied to the signal handler. Valid only for timers that notify via a signal.</dd> 
<dt><i>notify</i></dt> 
<dd>The part before the slash specifies the mechanism that this timer uses to deliver notifications, and is one of &quot;thread&quot;, &quot;signal&quot;, or &quot;none&quot;. Immediately following the slash is either the string &quot;tid&quot; for timers with <b>SIGEV_THREAD_ID</b> notification, or &quot;pid&quot; for timers that notify by other mechanisms. Following the &quot;.&quot; is the PID of the process (or the kernel thread ID of the thread) that will be delivered a signal if the timer delivers notifications via a signal.</dd> 
<dt><i>ClockID</i></dt> 
<dd>This field identifies the clock that the timer uses for measuring time. For most clocks, this is a number that matches one of the user-space <b>CLOCK_*</b> constants exposed via <i>&lt;time.h&gt;</i>. <b>CLOCK_PROCESS_CPUTIME_ID</b> timers display with a value of -6 in this field. <b>CLOCK_THREAD_CPUTIME_ID</b> timers display with a value of -2 in this field.</dd>
<dd>This file is available only when the kernel was configured with <b>CONFIG_CHECKPOINT_RESTORE</b>.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
