---
title: "capable.bt(8)"
name: "capable-bt"
section: "8"
letter: "c"
url: "/docs/linux/man/8-capable-bt/"
description: "capable.bt – Trace security capability checks (cap_capable())."
---

<p>capable.bt – Trace security capability checks (cap_capable()).</p> <h2>SYNOPSIS</h2>
<pre><code>capable.bt</code></pre><h2>DESCRIPTION</h2>
<p>This traces security capability checks in the kernel, and prints details for each call. This can be useful for general debugging, and also security enforcement: determining a white list of capabilities an application needs.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF, bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all capability checks system-wide:</dt> 
<dd># <b>capable.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of capability check: HH:MM:SS.</dd> 
<dt>UID</dt> 
<dd>User ID.</dd> 
<dt>PID</dt> 
<dd>Process ID.</dd> 
<dt>COMM</dt> 
<dd>Process name.</dd> 
<dt>CAP</dt> 
<dd>Capability number.</dd> 
<dt>NAME</dt> 
<dd>Capability name. See <a href="/docs/linux/man/7-capabilities/">capabilities</a>(7) for descriptions.</dd> 
<dt>AUDIT</dt> 
<dd>Whether this was an audit event.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This adds low-overhead instrumentation to capability checks, which are expected to be low frequency, however, that depends on the application. Test in a lab environment before use.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>This is a bpftrace version of the bcc tool of the same name. The bcc tool provides options to customize the output.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-capabilities/">capabilities</a>(7)</p>
