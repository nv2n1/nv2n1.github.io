---
title: "memcstat(1)"
name: "memcstat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-memcstat/"
description: "memstat – libmemcached Documentation"
---

<p>memstat – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<p>memstat [options] [stat args]</p><p>Gather statistics from a server</p><h2>DESCRIPTION</h2>
<p><b>memstat</b> dumps the state of <b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> servers. It prints all data to stdout.</p> <h2>OPTIONS</h2> <dl> 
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
<dt><b>-A|--args &lt;stat&gt;</b></dt> 
<dd>Stat args. <p><b>DEPRECATED:</b> use positional arguments.</p> </dd>
</dl><dl> 
<dt><b>-a|--analyze [&lt;arg&gt;]</b></dt> 
<dd>Analyze and print differences of a server cluster. A memory and uptime comparison is performed by default. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>--analyze[=default]</b></dt> 
<dd>Memory and uptime comparison.</dd>
</dl>

<dl> 
<dt><b>--analyze<b>=</b></b><i><b>latency</b></i></dt> 
<dd>Network latency comparison.</dd>
</dl>
<dl> 
<dt><b>-S|-server-version</b></dt> 
<dd>Obtain and print server version(s) only.</dd>
</dl><dl> 
<dt><b>--iterations</b></dt> 
<dd>Iteration count of GETs sent by the latency test (default: 1000).</dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b>MEMCACHED_SERVERS</b></dt> 
<dd>Specify a list of servers.</dd>
</dl><h2>NOTES</h2> <h3>PROGRAM PREFIX</h3>
<p>The prefix of this program is variable, i.e. it can be configured at build time.</p>
<p>Usually the client programs of <b>libmemcached-awesome</b> are prefixed with <b>mem</b>, like <b>memcat</b> or <b>memcp</b>.</p>
<p>It can be configured, though, to replace the prefix with something else like <b>mc</b>, in case of that, the client programs of <b>libmemcached-awesome</b> would be called <b>mccat</b>, <b>mccp</b>, etc. respectively.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b></p> <ul> <li>C/C++ Client Library for memcached</li> <li>Working with statistical information from a server</li>
</ul>
