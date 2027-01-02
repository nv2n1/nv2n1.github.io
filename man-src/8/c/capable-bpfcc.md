---
title: "capable-bpfcc(8)"
name: "capable-bpfcc"
section: "8"
letter: "c"
url: "/docs/linux/man/8-capable-bpfcc/"
description: "capable – Trace security capability checks (cap_capable())."
---

<p>capable – Trace security capability checks (cap_capable()).</p> <h2>SYNOPSIS</h2>
<pre><code>capable [-h] [-v] [-p PID] [-K] [-U] [-x] [--cgroupmap MAPPATH]
[--mntnsmap MAPPATH] [--unique]</code></pre><h2>DESCRIPTION</h2>
<p>This traces security capability checks in the kernel, and prints details for each call. This can be useful for general debugging, and also security enforcement: determining a white list of capabilities an application needs.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF, bcc.</p> <h2>OPTIONS</h2>
<p>-h USAGE message.</p>
<dl> 
<dt>-v</dt> 
<dd>Include non-audit capability checks. These are those deemed not interesting and not necessary to audit, such as CAP_SYS_ADMIN checks on memory allocation to affect the behavior of overcommit.</dd> 
<dt>-K</dt> 
<dd>Include kernel stack traces to the output.</dd> 
<dt>-U</dt> 
<dd>Include user-space stack traces to the output.</dd> 
<dt>-x</dt> 
<dd>Show extra fields in TID and INSETID columns.</dd> 
<dt>--cgroupmap MAPPATH</dt> 
<dd>Trace cgroups in this BPF map only (filtered in-kernel).</dd> 
<dt>--mntnsmap MAPPATH</dt> 
<dd>Trace mount namespaces in this BPF map only (filtered in-kernel).</dd> 
<dt>--unique</dt> 
<dd>Don't repeat stacks for the same PID or cgroup.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all capability checks system-wide:</dt> 
<dd># <b>capable</b></dd> 
<dt>Trace capability checks for PID 181:</dt> 
<dd># <b>capable -p 181</b></dd> 
<dt>Trace capability checks in a set of cgroups only (see special_filtering.md</dt> 
<dd>from bcc sources for more details): # <b>capable --cgroupmap /sys/fs/bpf/test01</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of capability check: HH:MM:SS.</dd> 
<dt>UID</dt> 
<dd>User ID.</dd> 
<dt>PID</dt> 
<dd>Process ID.</dd> 
<dt>COMM</dt> 
<dd>Process name. CAP Capability number. NAME Capability name. See <a href="/docs/linux/man/7-capabilities/">capabilities</a>(7) for descriptions.</dd> 
<dt>AUDIT</dt> 
<dd>Whether this was an audit event. Use -v to include non-audit events. INSETID Whether the INSETID bit was set (Linux &gt;= 5.1).</dd>
</dl> <h2>OVERHEAD</h2>
<p>This adds low-overhead instrumentation to capability checks, which are expected to be low frequency, however, that depends on the application. Test in a lab environment before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-capabilities/">capabilities</a>(7)</p>
