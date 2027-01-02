---
title: "shmsnoop-bpfcc(8)"
name: "shmsnoop-bpfcc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-shmsnoop-bpfcc/"
description: "shmsnoop – Trace System V shared memory syscalls. Uses Linux eBPF/bcc."
---

<p>shmsnoop – Trace System V shared memory syscalls. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>shmsnoop [-h] [-T] [-p] [-t] [-d DURATION] [-n NAME]</code></pre><h2>DESCRIPTION</h2>
<p>shmsnoop traces System V shared memory syscalls: shmget, shmat, shmdt, shmctl</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-T</dt> 
<dd>Include a timestamp column.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd> 
<dt>-t TID</dt> 
<dd>Trace this thread ID only (filtered in-kernel).</dd> 
<dt>-d DURATION</dt> 
<dd>Total duration of trace in seconds.</dd> 
<dt>-n NAME</dt> 
<dd>Only print command lines matching this command name (regex)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all shm* syscalls:</dt> 
<dd># <b>shmsnoop</b></dd> 
<dt>Trace all shm* syscalls, and include timestamps:</dt> 
<dd># <b>shmsnoop -T</b></dd> 
<dt>Only trace shm* syscalls where the process contains &quot;server&quot;:</dt> 
<dd># <b>shmsnoop -n server</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of shm syscall return, in seconds.</dd> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>COMM</dt> 
<dd>Process/command name.</dd> 
<dt>RET</dt> 
<dd>Return value of shm syscall.</dd> 
<dt>ARGS</dt> 
<dd>&quot;arg: value&quot; couples that represent given syscall arguments as described in their manpage</dd>
</dl> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Jiri Olsa</p> <h2>SEE ALSO</h2>
<p>opensnoop(1)</p>
