---
title: "dioddate(8)"
name: "dioddate"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dioddate/"
description: "dioddate – get server system time"
---

<p>dioddate – get server system time</p> <h2>SYNOPSIS</h2>
<pre><code>dioddate [OPTIONS] [-s NAME] [file [file...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>dioddate</b> obtains the current system time and zone information from a <b>diod</b> server by reading <i>ctl:date</i>. If the <i>--set-time</i> option is specified, sets the local system time on the client; otherwise prints the server time on stdout.</p>
<p>This is a simple way to obtain rough time synchronization before issuing a MUNGE-authenticated attach request, for example in a bootstrap environment where the &quot;ctl&quot; synthetic file system is exported with the &quot;noauth&quot; option.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s, --server NAME</i></dt> 
<dd>The server in IP[:PORT], HOST[:PORT], or /path/to/socket form (default localhost:564).</dd> 
<dt><i>-m, --msize SIZE</i></dt> 
<dd>The maximum request size including 9P headers (default 65536).</dd> 
<dt><i>-u, --uid UID</i></dt> 
<dd>Try to attach to the server as the specified user (default your effective uid).</dd> 
<dt><i>-t, --timeout SECS</i></dt> 
<dd>Force timeout after specified number of seconds (default no timeout).</dd> 
<dt><i>-S, --set-time</i></dt> 
<dd>Set the local system time to match the server's time.</dd>
</dl> <h2>SEE ALSO</h2>
<p>diod (8)</p>
