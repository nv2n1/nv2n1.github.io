---
title: "memccapable(1)"
name: "memccapable"
section: "1"
letter: "m"
url: "/docs/linux/man/1-memccapable/"
description: "memcapable – libmemcached Documentation"
---

<p>memcapable – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<p>memcapable [options]</p><p>Check a memcached server's capabilities and compatibility.</p><h2>DESCRIPTION</h2>
<p><b>memcapable</b> connects to the specified memcached server and tries to determine its capabilities by running various commands and verifying the response.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h hostname</b></dt> 
<dd>Specify the hostname to connect to. The default is <i>localhost</i>.</dd>
</dl><dl> 
<dt><b>-p port</b></dt> 
<dd>Specify the port number to connect to. The default is <i>11211</i>.</dd>
</dl><dl> 
<dt><b>-c</b></dt> 
<dd><b><a href="/docs/linux/man/3-abort/">abort</a>(3)</b> when detecting an error from the server.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>Print out the comparison when it detects an error from the server.</dd>
</dl><dl> 
<dt><b>-t n</b></dt> 
<dd>Set the timeout for an IO operation to/from the server to <i>n</i> seconds.</dd>
</dl><h2>NOTES</h2> <h3>PROGRAM PREFIX</h3>
<p>The prefix of this program is variable, i.e. it can be configured at build time.</p>
<p>Usually the client programs of <b>libmemcached-awesome</b> are prefixed with <b>mem</b>, like <b>memcat</b> or <b>memcp</b>.</p>
<p>It can be configured, though, to replace the prefix with something else like <b>mc</b>, in case of that, the client programs of <b>libmemcached-awesome</b> would be called <b>mccat</b>, <b>mccp</b>, etc. respectively.</p> <h3>CONTRIBUTED PROGRAM</h3>
<p>This is a contributed program.</p>
<p>This program doesn't follow the standard flag/option scheme.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1)</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3)</b></p>
