---
title: "dbslower-bpfcc(8)"
name: "dbslower-bpfcc"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dbslower-bpfcc/"
description: "dbslower – Trace MySQL/PostgreSQL server queries slower than a threshold."
---

<p>dbslower – Trace MySQL/PostgreSQL server queries slower than a threshold.</p> <h2>SYNOPSIS</h2>
<pre><code>dbslower [-v] [-p PID [PID ...]] [-x PATH] [-m THRESHOLD] {mysql,postgres}</code></pre><h2>DESCRIPTION</h2>
<p>This traces queries served by a MySQL or PostgreSQL server, and prints those that exceed a latency (query time) threshold. By default a threshold of 1 ms is used.</p>
<p>This uses User Statically-Defined Tracing (USDT) probes, a feature added to MySQL and PostgreSQL for DTrace support, but which may not be enabled on a given installation. See requirements. Alternatively, MySQL queries can be traced without the USDT support using the -x option.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF, bcc, and MySQL server with USDT probe support (when configuring the build: -DENABLE_DTRACE=1) or PostgreSQL server with USDT probe support (when configuring the build: --enable-dtrace).</p> <h2>OPTIONS</h2>
<p>-h Print usage message.</p>
<dl> 
<dt>-p PID</dt> 
<dd>Trace this PID. If no PID is specified, the tool will attempt to automatically detect the MySQL or PostgreSQL processes running on the system.</dd> 
<dt>-x PATH</dt> 
<dd>Path to MySQL binary. This option allow to MySQL queries even when USDT probes aren't enabled on the MySQL server.</dd> 
<dt>-m THRESHOLD</dt> 
<dd>Minimum query latency (duration) to trace, in milliseconds. Default is 1 ms.</dd> 
<dt>{mysql,postgres}</dt> 
<dd>The database engine to trace.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace MySQL server queries slower than 1 ms:</dt> 
<dd># <b>dbslower mysql</b></dd> 
<dt>Trace slower than 10 ms for PostgreSQL in process 408:</dt> 
<dd># <b>dbslower postgres -p 408 -m 10</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME(s)</dt> 
<dd>Time of query start, in seconds.</dd> 
<dt>PID</dt> 
<dd>Process ID of the traced server.</dd> 
<dt>MS</dt> 
<dd>Milliseconds for the query, from start to end.</dd> 
<dt>QUERY</dt> 
<dd>Query string, truncated to 256 characters.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This adds low-overhead instrumentation to queries, and only emits output data from kernel to user-level if they query exceeds the threshold. If the server query rate is less than 1,000/sec, the overhead is expected to be negligible. If the query rate is higher, test to gauge overhead.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein, Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>biosnoop(8), mysqld_qslower(8), dbstat(8)</p>
