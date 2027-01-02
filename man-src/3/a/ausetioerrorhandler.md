---
title: "AuSetIOErrorHandler(3)"
name: "ausetioerrorhandler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausetioerrorhandler/"
description: "AuSetIOErrorHandler"
---

<h2><b>Name</b></h2>
<p><b>AuSetIOErrorHandler</b> - set handler for fatal IO errors</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuBool (*AuSetIOErrorHandler(server, handler))()
AuServer *server;
AuBool (*handler)(AuServer *);</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>handler</i></dt> 
<dd>Specifies the fatal error handler. Use NULL to reinstall the default fatal error handler.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSetIOErrorHandler</b> sets the fatal I/O error handler and returns the previous error handler. The error handler will be invoked if a system call error occurs (for example, the connection to the server was lost). As this is assumed to be a fatal condition, the error handler routine should not return. If the I/O error handler does return, the client process exits.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuServerName</b>, <b>AuGetErrorDatabaseText</b>, <b>AuGetErrorText</b>, <b>AuSetErrorHandler</b>, <b>AuSynchronize</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
