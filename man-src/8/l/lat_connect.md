---
title: "lat_connect(8)"
name: "lat_connect"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_connect/"
description: "lat_connect – measure interprocess connection latency via TCP/IP"
---

<p>lat_connect – measure interprocess connection latency via TCP/IP</p> <h2>SYNOPSIS</h2>
<p>lat_connect -s</p><p>lat_connect [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ] hostname</p><p>lat_connect -S hostname</p><h2>DESCRIPTION</h2>
<p><b>lat_connect</b> is a client/server program that measures interprocess connection latencies. The benchmark times the creation and connection of an AF_INET (aka TCP/IP) socket to a remote server. Care is take that the connection time does not include any other overhead, such as the <i>gethostbyname()</i> or remote port lookups since these add more overhead than the connection establishment itself.</p>
<p><b>lat_connect</b> has three forms of usage: as a server (-s), as a client (lat_connect localhost), and as a shutdown (lat_connect -S localhost).</p> <h2>OUTPUT</h2>
<p>The reported time is in microseconds per connection. Output format is like so</p>
<p><b>TCP/IP connection cost to localhost: 1006 microseconds</b></p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
