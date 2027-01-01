---
title: "lat_http(8)"
name: "lat_http"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_http/"
description: "lat_fcntl – fcntl file locking benchmark"
---

<p>lat_fcntl – fcntl file locking benchmark</p> <h2>SYNOPSIS</h2>
<pre><code>lat_ctx [ -d ] [ -e ] [ -S ] serverhost [ port ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lat_http</b> is a client/server program that measures simple http transaction latencies. It has its own HTTP server, and it is meant to simply measure the minimum overall costs of simple HTTP ``GET'' transactions. It does not measure the performance of third-party HTTP servers.</p>
<p>The client simply makes a series of HTTP GET requests for files. The files are a fixed set of files included with the benchmark. No special care was made to ensure that the file sizes match and predetermined distribution.</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8), lat_connect(8), lat_tcp(8), lat_sig(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
