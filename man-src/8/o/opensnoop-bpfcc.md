---
title: "opensnoop-bpfcc(8)"
name: "opensnoop-bpfcc"
section: "8"
letter: "o"
url: "/docs/linux/man/8-opensnoop-bpfcc/"
description: "opensnoop – Trace open() syscalls. Uses Linux eBPF/bcc."
---

<p>opensnoop – Trace open() syscalls. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>opensnoop [-h] [-T] [-U] [-x] [-p PID] [-t TID] [-u UID]
[-d DURATION] [-n NAME] [-e] [-f FLAG_FILTER] [-F]
[--cgroupmap MAPPATH] [--mntnsmap MAPPATH]</code></pre><h2>DESCRIPTION</h2>
<p>opensnoop traces the open() syscall, showing which processes are attempting to open which files. This can be useful for determining the location of config and log files, or for troubleshooting applications that are failing, specially on startup.</p>
<p>This works by tracing the kernel sys_open() function using dynamic tracing, and will need updating to match any changes to this function.</p>
<p>This makes use of a Linux 4.4 feature (bpf_perf_event_output()); for kernels older than 4.4, see the version under tools/old, which uses an older mechanism.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-T</dt> 
<dd>Include a timestamp column.</dd> 
<dt>-U</dt> 
<dd>Show UID.</dd> 
<dt>-x</dt> 
<dd>Only print failed opens.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd> 
<dt>-t TID</dt> 
<dd>Trace this thread ID only (filtered in-kernel).</dd> 
<dt>-u UID</dt> 
<dd>Trace this UID only (filtered in-kernel).</dd> 
<dt>-d DURATION</dt> 
<dd>Total duration of trace in seconds.</dd> 
<dt>-n name</dt> 
<dd>Only print processes where its name partially matches 'name'</dd> 
<dt>-e</dt> 
<dd>Show extended fields.</dd> 
<dt>-f FLAG</dt> 
<dd>Filter on open() flags, e.g., O_WRONLY.</dd> 
<dt>-F</dt> 
<dd>Show full path for an open file with relative path.</dd> 
<dt>--cgroupmap MAPPATH</dt> 
<dd>Trace cgroups in this BPF map only (filtered in-kernel).</dd> 
<dt>--mntnsmap MAPPATH</dt> 
<dd>Trace mount namespaces in this BPF map only (filtered in-kernel).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all open() syscalls:</dt> 
<dd># <b>opensnoop</b></dd> 
<dt>Trace all open() syscalls, for 10 seconds only:</dt> 
<dd># <b>opensnoop -d 10</b></dd> 
<dt>Trace all open() syscalls, and include timestamps:</dt> 
<dd># <b>opensnoop -T</b></dd> 
<dt>Show UID:</dt> 
<dd># <b>opensnoop -U</b></dd> 
<dt>Trace only open() syscalls that failed:</dt> 
<dd># <b>opensnoop -x</b></dd> 
<dt>Trace PID 181 only:</dt> 
<dd># <b>opensnoop -p 181</b></dd> 
<dt>Trace UID 1000 only:</dt> 
<dd># <b>opensnoop -u 1000</b></dd> 
<dt>Trace all open() syscalls from processes where its name partially matches 'ed':</dt> 
<dd># <b>opensnoop -n ed</b></dd> 
<dt>Show extended fields:</dt> 
<dd># <b>opensnoop -e</b></dd> 
<dt>Only print calls for writing:</dt> 
<dd># <b>opensnoop -f O_WRONLY -f O_RDWR</b></dd> 
<dt>Trace a set of cgroups only (see special_filtering.md from bcc sources for more details):</dt> 
<dd># <b>opensnoop --cgroupmap /sys/fs/bpf/test01</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of the call, in seconds.</dd> 
<dt>UID</dt> 
<dd>User ID</dd> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>TID</dt> 
<dd>Thread ID</dd> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>FD</dt> 
<dd>File descriptor (if success), or -1 (if failed)</dd> 
<dt>ERR</dt> 
<dd>Error number (see the system's errno.h)</dd> 
<dt>FLAGS</dt> 
<dd>Flags passed to <a href="/docs/linux/man/2-open/">open</a>(2), in octal</dd> 
<dt>PATH</dt> 
<dd>Open path</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel open function and prints output for each event. As the rate of this is generally expected to be low (&lt; 1000/s), the overhead is also expected to be negligible. If you have an application that is calling a high rate of open()s, then test and understand overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg, Rocky Xing</p> <h2>SEE ALSO</h2>
<p>execsnoop(8), funccount(1)</p>
