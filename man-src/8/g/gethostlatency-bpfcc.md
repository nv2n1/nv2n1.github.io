---
title: "gethostlatency-bpfcc(8)"
name: "gethostlatency-bpfcc"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gethostlatency-bpfcc/"
description: "gethostlatency – Show latency for getaddrinfo/gethostbyname[2] calls. Uses Linux eBPF/bcc."
---

<p>gethostlatency – Show latency for getaddrinfo/gethostbyname[2] calls. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>gethostlatency</code></pre><h2>DESCRIPTION</h2>
<p>This traces and prints when getaddrinfo(), gethostbyname(), and gethostbyname2() are called, system wide, and shows the responsible PID and command name, latency of the call (duration) in milliseconds, and the host string.</p>
<p>This tool can be useful for identifying DNS latency, by identifying which remote host name lookups were slow, and by how much.</p>
<p>This makes use of a Linux 4.4 feature (bpf_perf_event_output()); for kernels older than 4.4, see the version under tools/old, which uses an older mechanism</p>
<p>This tool currently uses dynamic tracing of user-level functions and registers, and may need modifications to match your software and processor architecture.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-p PID</dt> 
<dd>Trace this process ID only.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace host lookups (getaddrinfo/gethostbyname[2]) system wide:</dt> 
<dd># <b>gethostlatency</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the command (HH:MM:SS).</dd> 
<dt>PID</dt> 
<dd>Process ID of the client performing the call.</dd> 
<dt>COMM</dt> 
<dd>Process (command) name of the client performing the call.</dd> 
<dt>HOST</dt> 
<dd>Host name string: the target of the lookup.</dd>
</dl> <h2>OVERHEAD</h2>
<p>The rate of lookups should be relatively low, so the overhead is not expected to be a problem.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</p>
