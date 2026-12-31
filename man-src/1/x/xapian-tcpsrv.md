---

title: "xapian-tcpsrv(1)"
name: "xapian-tcpsrv"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xapian-tcpsrv/"
description: "xapian-tcpsrv – TCP daemon for use with Xapian's remote backend"
---

<p>xapian-tcpsrv – TCP daemon for use with Xapian's remote backend</p> <h2>SYNOPSIS</h2>
<pre><code>xapian-tcpsrv [OPTIONS] DATABASE_PATH...</code></pre><h2>DESCRIPTION</h2>
<p>xapian-tcpsrv - TCP daemon for use with Xapian's remote backend</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--port</b> PORTNUM</dt> 
<dd>listen on port PORTNUM for connections (no default)</dd> 
<dt><b>--interface</b> ADDRESS</dt> 
<dd>listen on the interface associated with name or address ADDRESS (default is all interfaces)</dd> 
<dt><b>--idle-timeout</b> MSECS</dt> 
<dd>set timeout for idle connections (default: 60000ms)</dd> 
<dt><b>--active-timeout</b> MSECS</dt> 
<dd>set timeout for active connections (default: 15000ms)</dd> 
<dt><b>--timeout</b> MSECS</dt> 
<dd>set both timeout values</dd> 
<dt><b>--one-shot</b></dt> 
<dd>serve a single connection and exit</dd> 
<dt><b>--quiet</b></dt> 
<dd>disable information messages to stdout</dd> 
<dt><b>--writable</b></dt> 
<dd>allow updates</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
