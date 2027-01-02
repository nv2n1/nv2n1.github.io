---
title: "memcdump(1)"
name: "memcdump"
section: "1"
letter: "m"
url: "/docs/linux/man/1-memcdump/"
description: "memdump – libmemcached Documentation"
---

<p>memdump – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<p>memdump [options]</p><p>Dump a list of keys from a server.</p><h2>DESCRIPTION</h2>
<p><b>memdump</b> dumps a list of &quot;keys&quot; from all servers that it is told to fetch from. Because memcached does not guarantee to provide all keys it is not possible to get a complete &quot;dump&quot;.</p> <h2>OPTIONS</h2> <dl> 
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
<dt><b>-f|--file [&lt;file&gt;]</b></dt> 
<dd>Output to file instead of standard output. <p><i>NOTE:</i> defaults to &lt;key&gt; if no argument was provided.</p> </dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b>MEMCACHED_SERVERS</b></dt> 
<dd>Specify a list of servers.</dd>
</dl><h2>NOTES</h2> <h3>PROGRAM PREFIX</h3>
<p>The prefix of this program is variable, i.e. it can be configured at build time.</p>
<p>Usually the client programs of <b>libmemcached-awesome</b> are prefixed with <b>mem</b>, like <b>memcat</b> or <b>memcp</b>.</p>
<p>It can be configured, though, to replace the prefix with something else like <b>mc</b>, in case of that, the client programs of <b>libmemcached-awesome</b> would be called <b>mccat</b>, <b>mccp</b>, etc. respectively.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b></p>
