---
title: "AuSetErrorHandler(3)"
name: "auseterrorhandler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auseterrorhandler/"
description: "AuSetErrorHandler"
---

<h2><b>Name</b></h2>
<p><b>AuSetErrorHandler</b> - set nonfatal error handler</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuBool (*AuSetErrorHandler(server, handler))()
AuServer *server;
AuBool (*handler)(AuServer *, AuErrorEvent *);</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>handler</i></dt> 
<dd>Specifies the non-fatal error handler. Use NULL to reinstall the default handler.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSetErrorHandler</b> sets the non-fatal error handler and returns the previous handler. This error handler will be invoked whenever a non-fatal error (error event) is received. As this condition is not assumed to be fatal, it is acceptable for the error handler to return. However, the error handler should not call any functions (directly or indirectly) on the server that will generate protocol requests or that will look for input events.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuServerName</b>, <b>AuGetErrorDatabaseText</b>, <b>AuGetErrorText</b>, <b>AuSetIOErrorHandler</b>, <b>AuSynchronize</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
