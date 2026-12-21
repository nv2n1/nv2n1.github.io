---
title: "time_namespaces(7)"
name: "time_namespaces"
section: "7"
letter: "t"
url: "/docs/linux/man/7-time_namespaces/"
description: "time_namespaces – overview of Linux time namespaces"
---

<p>time_namespaces – overview of Linux time namespaces</p> <h2>DESCRIPTION</h2>
<p>Time namespaces virtualize the values of two system clocks:</p>
<dl> 
<dt>•</dt> 
<dd><b>CLOCK_MONOTONIC</b> (and likewise <b>CLOCK_MONOTONIC_COARSE</b> and <b>CLOCK_MONOTONIC_RAW</b>), a nonsettable clock that represents monotonic time since —as described by POSIX— &quot;some unspecified point in the past&quot;.</dd> 
<dt>•</dt> 
<dd><b>CLOCK_BOOTTIME</b> (and likewise <b>CLOCK_BOOTTIME_ALARM</b>), a nonsettable clock that is identical to <b>CLOCK_MONOTONIC</b>, except that it also includes any time that the system is suspended.</dd>
</dl>
<p>Thus, the processes in a time namespace share per-namespace values for these clocks. This affects various APIs that measure against these clocks, including: <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/2-clock_nanosleep/">clock_nanosleep</a></b>(2), <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2), <b><a href="/docs/linux/man/2-timer_settime/">timer_settime</a></b>(2), <b><a href="/docs/linux/man/2-timerfd_settime/">timerfd_settime</a></b>(2), and <i>/proc/uptime</i>.</p>
<p>Currently, the only way to create a time namespace is by calling <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2) with the <b>CLONE_NEWTIME</b> flag. This call creates a new time namespace but does <i>not</i> place the calling process in the new namespace. Instead, the calling process's subsequently created children are placed in the new namespace. This allows clock offsets (see below) for the new namespace to be set before the first process is placed in the namespace. The <i>/proc/</i>pid<i>/ns/time_for_children</i> symbolic link shows the time namespace in which the children of a process will be created. (A process can use a file descriptor opened on this symbolic link in a call to <b><a href="/docs/linux/man/2-setns/">setns</a></b>(2) in order to move into the namespace.)</p> <h3><i>/proc/</i>pid<i>/timens_offsets</i></h3>
<p>Associated with each time namespace are offsets, expressed with respect to the initial time namespace, that define the values of the monotonic and boot-time clocks in that namespace. These offsets are exposed via the file <i>/proc/</i>pid<i>/timens_offsets</i>. Within this file, the offsets are expressed as lines consisting of three space-delimited fields:</p>

<pre>&lt;clock-id&gt; &lt;offset-secs&gt; &lt;offset-nanosecs&gt;
</pre><p>The <i>clock-id</i> is a string that identifies the clock whose offsets are being shown. This field is either <i>monotonic</i>, for <b>CLOCK_MONOTONIC</b>, or <i>boottime</i>, for <b>CLOCK_BOOTTIME</b>. The remaining fields express the offset (seconds plus nanoseconds) for the clock in this time namespace. These offsets are expressed relative to the clock values in the initial time namespace. The <i>offset-secs</i> value can be negative, subject to restrictions noted below; <i>offset-nanosecs</i> is an unsigned value.</p>
<p>In the initial time namespace, the contents of the <i>timens_offsets</i> file are as follows:</p>

<pre>$<b> cat /proc/self/timens_offsets</b>
monotonic           0         0
boottime            0         0
</pre><p>In a new time namespace that has had no member processes, the clock offsets can be modified by writing newline-terminated records of the same form to the <i>timens_offsets</i> file. The file can be written to multiple times, but after the first process has been created in or has entered the namespace, <b><a href="/docs/linux/man/2-write/">write</a></b>(2)s on this file fail with the error <b>EACCES</b>. In order to write to the <i>timens_offsets</i> file, a process must have the <b>CAP_SYS_TIME</b> capability in the user namespace that owns the time namespace.</p>
<p>Writes to the <i>timens_offsets</i> file can fail with the following errors:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An <i>offset-nanosecs</i> value is greater than 999,999,999.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A <i>clock-id</i> value is not valid.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have the <b>CAP_SYS_TIME</b> capability.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>An <i>offset-secs</i> value is out of range. In particular;</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>offset-secs</i> can't be set to a value which would make the current time on the corresponding clock inside the namespace a negative value; and</dd> 
<dt>•</dt> 
<dd><i>offset-secs</i> can't be set to a value such that the time on the corresponding clock inside the namespace would exceed half of the value of the kernel constant <b>KTIME_SEC_MAX</b> (this limits the clock value to a maximum of approximately 146 years).</dd>
</dl> <p>In a new time namespace created by <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2), the contents of the <i>timens_offsets</i> file are inherited from the time namespace of the creating process.</p> <h2>NOTES</h2>
<p>Use of time namespaces requires a kernel that is configured with the <b>CONFIG_TIME_NS</b> option.</p>
<p>Note that time namespaces do not virtualize the <b>CLOCK_REALTIME</b> clock. Virtualization of this clock was avoided for reasons of complexity and overhead within the kernel.</p>
<p>For compatibility with the initial implementation, when writing a <i>clock-id</i> to the <i>/proc/</i>pid<i>/timens_offsets</i> file, the numerical values of the IDs can be written instead of the symbolic names show above; i.e., 1 instead of <i>monotonic</i>, and 7 instead of <i>boottime</i>. For readability, the use of the symbolic names over the numbers is preferred.</p>
<p>The motivation for adding time namespaces was to allow the monotonic and boot-time clocks to maintain consistent values during container migration and checkpoint/restore.</p> <h2>EXAMPLES</h2>
<p>The following shell session demonstrates the operation of time namespaces. We begin by displaying the inode number of the time namespace of a shell in the initial time namespace:</p>

<pre>$<b> readlink /proc/$$/ns/time</b>
time:[4026531834]
</pre><p>Continuing in the initial time namespace, we display the system uptime using <b><a href="/docs/linux/man/1-uptime/">uptime</a></b>(1) and use the <i>clock_times</i> example program shown in <b><a href="/docs/linux/man/2-clock_getres/">clock_getres</a></b>(2) to display the values of various clocks:</p>

<pre>$<b> uptime --pretty</b>
up 21 hours, 17 minutes
$<b> ./clock_times</b>
CLOCK_REALTIME : 1585989401.971 (18356 days +  8h 36m 41s)
CLOCK_TAI      : 1585989438.972 (18356 days +  8h 37m 18s)
CLOCK_MONOTONIC:      56338.247 (15h 38m 58s)
CLOCK_BOOTTIME :      76633.544 (21h 17m 13s)
</pre><p>We then use <b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1) to create a time namespace and execute a <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) shell. From the new shell, we use the built-in <b>echo</b> command to write records to the <i>timens_offsets</i> file adjusting the offset for the <b>CLOCK_MONOTONIC</b> clock forward 2 days and the offset for the <b>CLOCK_BOOTTIME</b> clock forward 7 days:</p>

<pre>$<b> PS1=</b>ns2#<b> sudo unshare -T -- bash --norc</b>
ns2#<b> echo </b>monotonic<b>$((2*24*60*60))</b>0&quot;<b>&gt;</b>/proc/$$/timens_offsets&quot;
ns2#<b> echo </b>boottime<b>$((7*24*60*60))</b>0&quot;<b>&gt;</b>/proc/$$/timens_offsets&quot;
</pre><p>Above, we started the <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) shell with the <b>--norc</b> option so that no start-up scripts were executed. This ensures that no child processes are created from the shell before we have a chance to update the <i>timens_offsets</i> file.</p>
<p>We then use <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1) to display the contents of the <i>timens_offsets</i> file. The execution of <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1) creates the first process in the new time namespace, after which further attempts to update the <i>timens_offsets</i> file produce an error.</p>

<pre>ns2#<b> cat /proc/$$/timens_offsets</b>
monotonic      172800         0
boottime       604800         0
ns2#<b> echo &quot;boottime $((9*24*60*60)) 0&quot; &gt; /proc/$$/timens_offsets</b>
bash: echo: write error: Permission denied
</pre><p>Continuing in the new namespace, we execute <b><a href="/docs/linux/man/1-uptime/">uptime</a></b>(1) and the <i>clock_times</i> example program:</p>

<pre>ns2#<b> uptime --pretty</b>
up 1 week, 21 hours, 18 minutes
ns2#<b> ./clock_times</b>
CLOCK_REALTIME : 1585989457.056 (18356 days +  8h 37m 37s)
CLOCK_TAI      : 1585989494.057 (18356 days +  8h 38m 14s)
CLOCK_MONOTONIC:     229193.332 (2 days + 15h 39m 53s)
CLOCK_BOOTTIME :     681488.629 (7 days + 21h 18m  8s)
</pre><p>From the above output, we can see that the monotonic and boot-time clocks have different values in the new time namespace.</p>
<p>Examining the <i>/proc/</i>pid<i>/ns/time</i> and <i>/proc/</i>pid<i>/ns/time_for_children</i> symbolic links, we see that the shell is a member of the initial time namespace, but its children are created in the new namespace.</p>

<pre>ns2#<b> readlink /proc/$$/ns/time</b>
time:[4026531834]
ns2#<b> readlink /proc/$$/ns/time_for_children</b>
time:[4026532900]
ns2#<b> readlink /proc/self/ns/time</b>  # Creates a child process
time:[4026532900]
</pre><p>Returning to the shell in the initial time namespace, we see that the monotonic and boot-time clocks are unaffected by the <i>timens_offsets</i> changes that were made in the other time namespace:</p>

<pre>$<b> uptime --pretty</b>
up 21 hours, 19 minutes
$<b> ./clock_times</b>
CLOCK_REALTIME : 1585989401.971 (18356 days +  8h 38m 51s)
CLOCK_TAI      : 1585989438.972 (18356 days +  8h 39m 28s)
CLOCK_MONOTONIC:      56338.247 (15h 41m  8s)
CLOCK_BOOTTIME :      76633.544 (21h 19m 23s)
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nsenter/">nsenter</a></b>(1), <b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1), <b><a href="/docs/linux/man/2-clock_settime/">clock_settime</a></b>(2), <b><a href="/docs/linux/man/2-setns/">setns</a></b>(2), <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2), <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
