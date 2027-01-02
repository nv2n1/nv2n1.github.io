---
title: "spfdsnoop-bpfcc(8)"
name: "spfdsnoop-bpfcc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-spfdsnoop-bpfcc/"
description: "sofdsnoop – Trace FDs passed through unix sockets. Uses Linux eBPF/bcc."
---

<p>sofdsnoop – Trace FDs passed through unix sockets. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>sofdsnoop [-h] [-T] [-p PID] [-t TID] [-n NAME] [-d DURATION]</code></pre><h2>DESCRIPTION</h2>
<p>sofdsnoop traces FDs passed through unix sockets</p>
<p>Every file descriptor that is passed via unix sockets os displayed on separate line together with process info (TID/COMM columns), ACTION details (SEND/RECV), file descriptor number (FD) and its translation to file if available (NAME).</p>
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
<dt>Trace all sockets:</dt> 
<dd># <b>sofdsnoop</b></dd> 
<dt>Trace all sockets, and include timestamps:</dt> 
<dd># <b>sofdsnoop -T</b></dd> 
<dt>Only trace sockets where the process contains &quot;server&quot;:</dt> 
<dd># <b>sofdsnoop -n server</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of SEDN/RECV actions, in seconds.</dd> 
<dt>ACTION</dt> 
<dd>Operation on the fd SEND/RECV.</dd> 
<dt>TID</dt> 
<dd>Process TID</dd> 
<dt>COMM</dt> 
<dd>Parent process/command name.</dd> 
<dt>SOCKET</dt> 
<dd>The socket carrier.</dd> 
<dt>FD</dt> 
<dd>file descriptor number</dd> 
<dt>NAME</dt> 
<dd>file name for SEND lines</dd>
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
