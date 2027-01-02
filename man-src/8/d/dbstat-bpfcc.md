---
title: "dbstat-bpfcc(8)"
name: "dbstat-bpfcc"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dbstat-bpfcc/"
description: "dbstat – Collect histograms of MySQL/PostgreSQL query latencies."
---

<p>dbstat – Collect histograms of MySQL/PostgreSQL query latencies.</p> <h2>SYNOPSIS</h2>
<pre><code>dbstat [-v] [-p PID [PID ...]] [-m THRESHOLD] [-u] [-i INTERVAL] {mysql,postgres}</code></pre><h2>DESCRIPTION</h2>
<p>This traces queries served by a MySQL or PostgreSQL server, and collects a histogram of query latencies. The histogram is printed at the end of collection, or at specified intervals.</p>
<p>This uses User Statically-Defined Tracing (USDT) probes, a feature added to MySQL and PostgreSQL for DTrace support, but which may not be enabled on a given installation. See requirements.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF, bcc, and MySQL server with USDT probe support (when configuring the build: -DENABLE_DTRACE=1) or PostgreSQL server with USDT probe support (when configuring the build: --enable-dtrace).</p> <h2>OPTIONS</h2>
<p>-h Print usage message.</p>
<dl> 
<dt>-p PID</dt> 
<dd>Trace this PID. If no PID is specified, the tool will attempt to automatically detect the MySQL or PostgreSQL processes running on the system.</dd> 
<dt>-m THRESHOLD</dt> 
<dd>Minimum query latency (duration) to trace, in milliseconds. Default is all queries.</dd> 
<dt>-u</dt> 
<dd>Display query latencies in microseconds (default: milliseconds).</dd> 
<dt>-i INTERVAL</dt> 
<dd>Print summaries (histograms) at this interval, specified in seconds.</dd> 
<dt>{mysql,postgres}</dt> 
<dd>The database engine to trace.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Display histogram of MySQL query latencies:</dt> 
<dd># <b>dbstat mysql</b></dd> 
<dt>Display histogram of PostgreSQL query latencies slower than 10ms in pid 408:</dt> 
<dd># <b>dbstat postgres -p 408 -m 10</b></dd> 
<dt>Display histogram of PostgreSQL query latencies at 3-second intervals:</dt> 
<dd># <b>dbstat postgres -i 3</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>This adds low-overhead instrumentation to queries, and only emits output data from kernel to user-level if they query exceeds the threshold. If the server query rate is less than 1,000/sec, the overhead is expected to be negligible. If the query rate is higher, test to gauge overhead.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein</p> <h2>SEE ALSO</h2>
<p>dbslower(8)</p>
