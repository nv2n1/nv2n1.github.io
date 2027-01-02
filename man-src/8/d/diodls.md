---
title: "diodls(8)"
name: "diodls"
section: "8"
letter: "d"
url: "/docs/linux/man/8-diodls/"
description: "diodls – list files by attaching directly to diod server"
---

<p>diodls – list files by attaching directly to diod server</p> <h2>SYNOPSIS</h2>
<pre><code>diodls [OPTIONS] [-s NAME] [-a aname] [file [file...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>diodls</b> connects to a <b>diod</b> server, attaches to the mount point <i>aname</i>, and lists the specified files or directories.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-a, --aname NAME</i></dt> 
<dd>The file system name on the server (default ctl). Note that the &quot;ctl&quot; synthetic file system must be explicitly exported.</dd> 
<dt><i>-s, --server NAME</i></dt> 
<dd>The server in IP[:PORT], HOST[:PORT], or /path/to/socket form (default localhost:564).</dd> 
<dt><i>-m, --msize SIZE</i></dt> 
<dd>The maximum request size including 9P headers (default 65536).</dd> 
<dt><i>-u, --uid UID</i></dt> 
<dd>Try to attach to the server as the specified user (default your effective uid).</dd> 
<dt><i>-t, --timeout SECS</i></dt> 
<dd>Force timeout after specified number of seconds (default no timeout).</dd> 
<dt><i>-l, --long</i></dt> 
<dd>List stat information in addition to file names.</dd> 
<dt><i>-p, --privport</i></dt> 
<dd>Connect from a socket bound to a port in the range of 512-1023, available to root only. This can be used in conjunction with the <i>privport</i> export option.</dd>
</dl> <h2>SEE ALSO</h2>
<p>diod (8)</p>
