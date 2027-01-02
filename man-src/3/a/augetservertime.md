---
title: "AuGetServerTime(3)"
name: "augetservertime"
section: "3"
letter: "a"
url: "/docs/linux/man/3-augetservertime/"
description: "AuGetServerTime"
---

<h2><b>Name</b></h2>
<p><b>AuGetServerTime</b> - get current server time</p> <h2><b>Synopsis</b></h2>
<pre><code>AuTime AuGetServerTime(server, status)
AuServer *server;
AuStatus *status; /* RETURN */</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuGetServerTime</b> returns the current time from the audio server.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
