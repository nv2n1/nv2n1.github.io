---
title: "diodload(8)"
name: "diodload"
section: "8"
letter: "d"
url: "/docs/linux/man/8-diodload/"
description: "diodload – create artificial diod load"
---

<p>diodload – create artificial diod load</p> <h2>SYNOPSIS</h2>
<pre><code>diodload [OPTIONS] [-s NAME]</code></pre><h2>DESCRIPTION</h2>
<p><b>diodload</b> connects to a <b>diod</b> server and issues requests. Unless changed with <i>-g</i>, each thread copies from <i>ctl:zero</i> to <i>ctl:null</i>. Note that the &quot;ctl&quot; synthetic file system must be explicitly exported.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s, --server NAME</i></dt> 
<dd>The server in IP[:PORT], HOST[:PORT], or /path/to/socket form default localhost:564).</dd> 
<dt><i>-m, --msize SIZE</i></dt> 
<dd>Specifiy the maximum size of a protocol unit (default 65536).</dd> 
<dt><i>-r, --runtime SECS</i></dt> 
<dd>Specify the runtime in seconds (default 10).</dd> 
<dt><i>-n, --numthreads NUM</i></dt> 
<dd>Specify the number of concurrent threads making requests (default 16).</dd> 
<dt><i>-g, --getattr</i></dt> 
<dd>Issue a stream of getattrs on <i>ctl:null</i> instead of the default load.</dd>
</dl> <h2>SEE ALSO</h2>
<p>diod (8)</p>
