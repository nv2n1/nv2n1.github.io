---
title: "diodshowmount(8)"
name: "diodshowmount"
section: "8"
letter: "d"
url: "/docs/linux/man/8-diodshowmount/"
description: "diodshowmount – list diod server connections"
---

<p>diodshowmount – list diod server connections</p> <h2>SYNOPSIS</h2>
<pre><code>diodshowmount [OPTIONS] [-s NAME]</code></pre><h2>DESCRIPTION</h2>
<p><b>diodshowmount</b> connects to a <b>diod</b> server and displays a list of clients connected to that server in hostlist format, with domain name suffixes stripped. With no options, it reads &quot;ctl:version&quot; from &quot;localhost&quot;. Note that the &quot;ctl&quot; synthetic file system must be explicitly exported.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s, --server NAME</i></dt> 
<dd>The server in IP[:PORT], HOST[:PORT], or /path/to/socket form (default localhost:564).</dd> 
<dt><i>-m, --msize SIZE</i></dt> 
<dd>The maximum request size including 9P headers (default 65536).</dd> 
<dt><i>-u, --uid UID</i></dt> 
<dd>Try to attach to the server as the specified user (default your effective uid).</dd> 
<dt><i>-t, --timeout SECS</i></dt> 
<dd>Force timeout after specified number of seconds (default no timeout).</dd> 
<dt><i>-l, --long</i></dt> 
<dd>List clients one per line without removing domain name suffixes, if any.</dd>
</dl> <h2>SEE ALSO</h2>
<p>diod (8)</p>
