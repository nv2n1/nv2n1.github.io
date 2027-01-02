---
title: "memccp(1)"
name: "memccp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-memccp/"
description: "memcp – libmemcached Documentation"
---

<p>memcp – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<p>memcp [options] --servers &lt;hostname[:port]...&gt; &lt;file...&gt;</p><p>Copy files to a collection of memcached servers.</p><h2>DESCRIPTION</h2>
<p><b>memcp</b> copies one or more files into <b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> servers. It is similar to the standard UNIX <b><a href="/docs/linux/man/1-cp/">cp</a>(1)</b> command.</p>
<p>The key names will be the names of the files, without any directory path.</p> <h2>OPTIONS</h2> <dl> 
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
<dt><b>-e|--expire &lt;expiration&gt;</b></dt> 
<dd>Use <i>expiration</i> seconds (or a UNIX timestamp).</dd>
</dl><dl> 
<dt><b>-H|--hash &lt;algorithm&gt;</b></dt> 
<dd>Use <i>algorithm</i> as key hash algo. See <b>memcached_behavior_t::MEMCACHED_BEHAVIOR_HASH</b>.</dd>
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
<dt><b>-F|--flags &lt;number&gt;</b></dt> 
<dd>Use <i>number</i> as key's flags.</dd>
</dl><dl> 
<dt><b>-U|--udp</b></dt> 
<dd>Enable UDP operation mode.</dd>
</dl><dl> 
<dt><b>-S|--set</b></dt> 
<dd>Issue <i>SET</i> command(s). This is the default mode. See also <b>-A|--add</b> and <b>-R|--replace</b>.</dd>
</dl><dl> 
<dt><b>-A|--add</b></dt> 
<dd>Issue <i>ADD</i> command(s).</dd>
</dl><dl> 
<dt><b>-R|--replace</b></dt> 
<dd>Issue <i>REPLACE</i> command(s).</dd>
</dl><dl> 
<dt><b>-.|--basename</b></dt> 
<dd>Use basename of path as key (default).</dd>
</dl><dl> 
<dt><b>-+|--relative</b></dt> 
<dd>Use relative path (as passed), instead of basename only.</dd>
</dl><dl> 
<dt><b>-/|--absolute</b></dt> 
<dd>Use absolute path (real path), instead of basename only.</dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b>MEMCACHED_SERVERS</b></dt> 
<dd>Specify a list of servers.</dd>
</dl><h2>NOTES</h2> <h3>PROGRAM PREFIX</h3>
<p>The prefix of this program is variable, i.e. it can be configured at build time.</p>
<p>Usually the client programs of <b>libmemcached-awesome</b> are prefixed with <b>mem</b>, like <b>memcat</b> or <b>memcp</b>.</p>
<p>It can be configured, though, to replace the prefix with something else like <b>mc</b>, in case of that, the client programs of <b>libmemcached-awesome</b> would be called <b>mccat</b>, <b>mccp</b>, etc. respectively.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b> <b><a href="/docs/linux/man/3-memcached_behavior/">memcached_behavior</a>(3)</b></p>
