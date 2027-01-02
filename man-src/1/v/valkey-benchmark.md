---
title: "valkey-benchmark(1)"
name: "valkey-benchmark"
section: "1"
letter: "v"
url: "/docs/linux/man/1-valkey-benchmark/"
description: "valkey-benchmark – Benchmark a Valkey instance"
---

<p>valkey-benchmark – Benchmark a Valkey instance</p> <h2>SYNOPSIS</h2>
<pre><code>valkey-benchmark [-h &lt;host&gt;] [-p &lt;port&gt;] [-c &lt;clients&gt;] [-n &lt;requests]&gt; [-k &lt;boolean&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Valkey is a key-value database. It is similar to memcached but the dataset is not volatile and other datatypes (such as lists and sets) are natively supported.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h hostname</dt> 
<dd>Server hostname (default 127.0.0.1)</dd> 
<dt>-p port</dt> 
<dd>Server port (default 6379)</dd> 
<dt>-s socket</dt> 
<dd>Server socket (overrides host and port)</dd> 
<dt>-a password</dt> 
<dd>Password for Valkey Auth</dd> 
<dt>-c clients</dt> 
<dd>Number of parallel connections (default 50)</dd> 
<dt>-n requests</dt> 
<dd>Total number of requests (default 100000)</dd> 
<dt>-d size</dt> 
<dd>Data size of SET/GET value in bytes (default 2)</dd> 
<dt>-dbnum db</dt> 
<dd>SELECT the specified db number (default 0)</dd> 
<dt>-k boolean</dt> 
<dd>1=keep alive 0=reconnect (default 1)</dd> 
<dt>-r keyspacelen</dt> 
<dd>Use random keys for SET/GET/INCR, random values for SADD Using this option the benchmark will get/set keys in the form mykey_rand000000012456 instead of constant keys, the &lt;keyspacelen&gt; argument determines the max number of values for the random number. For instance if set to 10 only rand000000000000 - rand000000000009 range will be allowed.</dd> 
<dt>-P numreq</dt> 
<dd>Pipeline &lt;numreq&gt; requests. Default 1 (no pipeline).</dd> 
<dt>-q</dt> 
<dd>Quiet. Just show query/sec values</dd> 
<dt>--csv</dt> 
<dd>Ourput in CSV format</dd> 
<dt>-l</dt> 
<dd>Loop. Run the tests forever</dd> 
<dt>-I</dt> 
<dd>Idle mode. Just open N idle connections and wait.</dd> 
<dt>-D</dt> 
<dd>Debug mode. more verbose.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>valkey-benchmark</b> was written by Salvatore Sanfilippo.</p>
<p>This manual page was written by Chris Lamb &lt;lamby@debian.org&gt; for the Debian project (but may be used by others).</p>
