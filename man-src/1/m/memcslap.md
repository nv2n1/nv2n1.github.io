---
title: "memcslap(1)"
name: "memcslap"
section: "1"
letter: "m"
url: "/docs/linux/man/1-memcslap/"
description: "memslap – libmemcached Documentation"
---

<p>memslap – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<p>memslap [options]</p><p>Load testing and benchmarking a server</p><h2>DESCRIPTION</h2>
<p><b>memslap</b> is a load generation and benchmark tool for <b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> servers. It generates configurable workload such as threads, concurrencies, connections, run time, overwrite, miss rate, key size, value size, get/set proportion, expected throughput, and so on.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h|--help</b></dt> 
<dd>Display help.</dd>
</dl><dl> 
<dt><b>-V|--version</b></dt> 
<dd>Display version.</dd>
</dl><dl> 
<dt><b>-q|--quiet</b></dt> 
<dd>Operate quietly.</dd>
</dl><dl> 
<dt><b>-v|--verbose</b></dt> 
<dd>Operate more verbosely.</dd>
</dl><dl> 
<dt><b>-d|--debug</b></dt> 
<dd>See <b>-v|--verbose</b>.</dd>
</dl><dl> 
<dt><b>-s|--servers &lt;list of servers&gt;</b></dt> 
<dd>Specify the list of servers as <i>hostname[:port][,hostname[:port]...]</i>.</dd>
</dl><dl> 
<dt><b>-n|--non-blocking</b></dt> 
<dd>Enable non-blocking operations.</dd>
</dl><dl> 
<dt><b>-N|--tcp-nodelay</b></dt> 
<dd>Disable Nagle's algorithm.</dd>
</dl><dl> 
<dt><b>-b|--binary</b></dt> 
<dd>Enable binary protocol.</dd>
</dl><dl> 
<dt><b>-B|--buffer</b></dt> 
<dd>Buffer requests.</dd>
</dl><dl> 
<dt><b>-u|--username &lt;username&gt;</b></dt> 
<dd>Use <i>username</i> for SASL authentication.</dd>
</dl><dl> 
<dt><b>-p|--password &lt;password&gt;</b></dt> 
<dd>Use <i>password</i> for SASL authentication.</dd>
</dl><dl> 
<dt><b>-H|--hash &lt;algorithm&gt;</b></dt> 
<dd>Use <i>algorithm</i> as key hash algo. See <b>memcached_behavior_t::MEMCACHED_BEHAVIOR_HASH</b>.</dd>
</dl><dl> 
<dt><b>-U|--udp</b></dt> 
<dd>Enable UDP operation mode.</dd>
</dl><dl> 
<dt><b>-R|--noreply</b></dt> 
<dd>Enable the NOREPLY behavior for storage commands.</dd>
</dl><dl> 
<dt><b>-F|--flush</b></dt> 
<dd>Flush all servers prior test.</dd>
</dl><dl> 
<dt><b>-t|--test &lt;arg&gt;</b></dt> 
<dd>Test to perform (options: get, mget, set; default: get).</dd>
</dl><dl> 
<dt><b>-c|--concurrency &lt;num&gt;</b></dt> 
<dd>Concurrency (number of threads to start; default: 1).</dd>
</dl><dl> 
<dt><b>-e|--execute-number &lt;num&gt;</b></dt> 
<dd>Number of times to execute the tests (default: 10000).</dd>
</dl><dl> 
<dt><b>-l|--initial-load &lt;num&gt;</b></dt> 
<dd>Number of keys to load before executing tests (default: 10000).</dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b>MEMCACHED_SERVERS</b></dt> 
<dd>Specify a list of servers.</dd>
</dl><h2>NOTES</h2> <h3>PROGRAM PREFIX</h3>
<p>The prefix of this program is variable, i.e. it can be configured at build time.</p>
<p>Usually the client programs of <b>libmemcached-awesome</b> are prefixed with <b>mem</b>, like <b>memcat</b> or <b>memcp</b>.</p>
<p>It can be configured, though, to replace the prefix with something else like <b>mc</b>, in case of that, the client programs of <b>libmemcached-awesome</b> would be called <b>mccat</b>, <b>mccp</b>, etc. respectively.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b></p> <dl> 
<dt>•</dt> 
<dd>C/C++ Client Library for memcached</dd>
</dl>
