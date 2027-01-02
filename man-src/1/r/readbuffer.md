---
title: "readbuffer(1)"
name: "readbuffer"
section: "1"
letter: "r"
url: "/docs/linux/man/1-readbuffer/"
description: "readbuffer – read input from devices which don't like constant stopping and starting"
---

<p>readbuffer – read input from devices which don't like constant stopping and starting</p> <h2>SYNOPSIS</h2>
<pre><code>readbuffer [--mlock] [size]</code></pre><h2>DESCRIPTION</h2>
<p><b>readbuffer</b> reads data on standard input and writes it to standard output. It will internally buffer up to <i>size</i> megabytes of data, and will only read more data when the buffer is at least 75% empty.</p>
<p><i>size</i> may also be suffixed with <b>m</b>, <b>k</b>, or <b>b</b> to indicate that it is in megabytes (2^20), kilobytes (2^10) or bytes.</p>
<p>It is intended for use in situations where many small reads are undesirable for performance reasons, e.g. tape drives.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--mlock</b></dt> 
<dd>Calls <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2) to lock the buffer into memory.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>writebuffer</b>(1), <b><a href="/docs/linux/man/2-mlock/">mlock</a></b>(2)</p>
