---
title: "debvm-waitssh(1)"
name: "debvm-waitssh"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debvm-waitssh/"
description: "debvm-waitssh – Wait for a ssh server to be reachable"
---

<p>debvm-waitssh – Wait for a ssh server to be reachable</p> <h2>SYNOPSIS</h2>
<pre><code>debvm-waitssh [-q] [-t timeout] [hostname:]port</code></pre><h2>DESCRIPTION</h2>
<p><b>debvm-waitssh</b> can be used to wait for a virtual machine with exposed ssh port to be reachable on that port. If no hostname is given, <b>127.0.0.1</b> is assumed. No authentication is attempted by <b>debvm-waitssh</b>, so neither a username nor a key have to be supplied.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> <i>timeout</i>, <b>--timeout</b>=<i>timeout</i></dt> 
<dd>Set the maximum duration for waiting in seconds. Defaults to one minute.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Be quiet. Do not output a message when the timeout has been reached without success.</dd>
</dl> <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>The server is reachable.</dd> 
<dt><b>1</b></dt> 
<dd>A timeout was reached before the server answered.</dd> 
<dt><b>2</b></dt> 
<dd>Usage error.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>    debvm-run(1)
</pre>
