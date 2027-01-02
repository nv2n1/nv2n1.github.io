---
title: "mysqld_qslower-bpfcc(8)"
name: "mysqld_qslower-bpfcc"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mysqld_qslower-bpfcc/"
description: "mysqld_qslower – Trace MySQL server queries slower than a threshold."
---

<p>mysqld_qslower – Trace MySQL server queries slower than a threshold.</p> <h2>SYNOPSIS</h2>
<pre><code>mysqld_qslower PID [min_ms]</code></pre><h2>DESCRIPTION</h2>
<p>This traces queries served by a MySQL server, and prints those that exceed a custom latency (query duration) threshold. By default, a minimum threshold of 1 millisecond is used. If a threshold of 0 is used, all queries are printed.</p>
<p>This uses User Statically-Defined Tracing (USDT) probes, a feature added to MySQL for DTrace support, but which may not be enabled on a given MySQL installation. See requirements.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF, bcc, and MySQL server with USDT probe support (when configuring the build: -DENABLE_DTRACE=1).</p> <h2>OPTIONS</h2>
<p>PID Trace this mysqld PID.</p>
<dl> 
<dt>min_ms</dt> 
<dd>Minimum query latency (duration) to trace, in milliseconds. Default is 1 ms.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace MySQL server queries slower than 1 ms for PID 1981:</dt> 
<dd># <b>mysqld_qslower 1981</b></dd> 
<dt>Trace slower than 10 ms for PID 1981:</dt> 
<dd># <b>mysqld_qslower 1981 10</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of query start, in seconds.</dd> 
<dt>PID</dt> 
<dd>Process ID of the traced server.</dd> 
<dt>MS</dt> 
<dd>Milliseconds for the query, from start to end.</dd> 
<dt>QUERY</dt> 
<dd>Query string, truncated to 128 characters.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This adds low-overhead instrumentation to MySQL queries, and only emits output data from kernel to user-level if they query exceeds the threshold. If the server query rate is less than 1,000/sec, the overhead is expected to be negligible. If the query rate is higher, test to gauge overhead.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>biosnoop(8)</p>
