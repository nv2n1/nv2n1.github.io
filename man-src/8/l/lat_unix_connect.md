---
title: "lat_unix_connect(8)"
name: "lat_unix_connect"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_unix_connect/"
description: "lat_unix_connect – measure interprocess connection latency via UNIX sockets"
---

<p>lat_unix_connect – measure interprocess connection latency via UNIX sockets</p> <h2>SYNOPSIS</h2>
<p>lat_unix_connect -s</p><p>lat_unix_connect [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ]</p><p>lat_unix_connect -S</p><h2>DESCRIPTION</h2>
<p><b>lat_unix_connect</b> is a client/server program that measures interprocess connection latencies. The benchmark times the creation and connection of an AF_UNIX socket to a local server.</p>
<p><b>lat_connect</b> has three forms of usage: as a server (-s), as a client (lat_connect), and as a shutdown (lat_connect -S).</p> <h2>OUTPUT</h2>
<p>The reported time is in microseconds per connection. Output format is like so</p>
<p><b>UNIX connection cost: 1006 microseconds</b></p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
