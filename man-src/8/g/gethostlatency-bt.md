---
title: "gethostlatency.bt(8)"
name: "gethostlatency-bt"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gethostlatency-bt/"
description: "gethostlatency.bt – Show latency for getaddrinfo/gethostbyname[2] calls. Uses bpftrace/eBPF."
---

<p>gethostlatency.bt – Show latency for getaddrinfo/gethostbyname[2] calls. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>gethostlatency.bt</code></pre><h2>DESCRIPTION</h2>
<p>This traces and prints when gethostbyaddr(), getaddrinfo(), gethostbyname(), and gethostbyname2() are called, system wide, and shows the responsible PID and command name, latency of the call (duration) in milliseconds, and the host string.</p>
<p>This tool can be useful for identifying DNS latency, by identifying which remote host name lookups were slow, and by how much.</p>
<p>This tool currently uses dynamic tracing of user-level functions and registers, and may need modifications to match your software and processor architecture.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace host lookups (getaddrinfo/gethostbyname[2]) system wide:</dt> 
<dd># <b>gethostlatency.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the command (HH:MM:SS).</dd> 
<dt>PID</dt> 
<dd>Process ID of the client performing the call.</dd> 
<dt>COMM</dt> 
<dd>Process (command) name of the client performing the call.</dd> 
<dt>LATms</dt> 
<dd>Latency of the call, in milliseconds.</dd> 
<dt>HOST</dt> 
<dd>Host name string: the target of the lookup.</dd>
</dl> <h2>OVERHEAD</h2>
<p>The rate of lookups should be relatively low, so the overhead is not expected to be a problem.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>This is a bpftrace version of the bcc tool of the same name. The bcc tool provides command line options.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8), <a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a>(3), <a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a>(3)</p>
