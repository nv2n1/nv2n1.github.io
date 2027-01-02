---
title: "AuGetErrorText(3)"
name: "augeterrortext"
section: "3"
letter: "a"
url: "/docs/linux/man/3-augeterrortext/"
description: "AuGetErrorText"
---

<h2><b>Name</b></h2>
<p><b>AuGetErrorText</b> - get a description of an error code</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
void AuGetErrorText(server, code, buffer_return, length)
AuServer *server;
int code;
char *buffer_return; /* RETURN */
int length;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>code</i></dt> 
<dd>Specifies the error code to obtain a description of.</dd> 
<dt><i>buffer_return</i></dt> 
<dd>Returns the error description.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the length of the buffer.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuGetErrorText</b> copies a NUL-terminated string describing <i>code</i> into <i>buffer_return</i>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuServerName</b>, <b>AuGetErrorDatabaseText</b>, <b>AuSetErrorHandler</b>, <b>AuSetIOErrorHandler</b>, <b>AuSynchronize</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
