---
title: "AuGetErrorDatabaseText(3)"
name: "augeterrordatabasetext"
section: "3"
letter: "a"
url: "/docs/linux/man/3-augeterrordatabasetext/"
description: "AuGetErrorDatabaseText"
---

<h2><b>Name</b></h2>
<p><b>AuGetErrorDatabaseText</b> - get an error message from the error database</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
void AuGetErrorDatabaseText(server, name, message, default_string, buffer_return, length)
AuServer *server;
char *name;
char *message;
char *default_string;
char *buffer_return; /* RETURN */
int length;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the application.</dd> 
<dt><i>message</i></dt> 
<dd>Specifies the type of the error message.</dd> 
<dt><i>default_string</i></dt> 
<dd>Specifies the default error message if none is found in the database.</dd> 
<dt><i>buffer_return</i></dt> 
<dd>Returns the error description.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the size of the buffer.</dd>
</dl> <h2><b>Description</b></h2>
<p>The <b>AuGetErrorDatabaseText</b> function copies the <i>default_string</i> and returns it in <i>buffer_return</i>. The <i>name</i> and <i>message</i> arguments are ignored.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuServerName</b>, <b>AuGetErrorText</b>, <b>AuSetErrorHandler</b>, <b>AuSetIOErrorHandler</b>, <b>AuSynchronize</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
