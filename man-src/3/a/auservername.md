---
title: "AuServerName(3)"
name: "auservername"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auservername/"
description: "AuServerName"
---

<h2><b>Name</b></h2>
<p><b>AuServerName</b> - get name of the server to use.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
char *AuServerName(string)
char *string;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>string</i></dt> 
<dd>Specifies the default name.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuServerName</b> returns the name of the server to use or an empty string if it can not determine the proper value. If <i>string</i> isn't NULL or a pointer to NUL, <b>AuServerName</b> returns <i>string</i>, otherwise, <b>AuServerName</b> looks in the enviroment for <b>AUDIOSERVER</b> or if thats not set, <b>DISPLAY</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuGetErrorDatabaseText</b>, <b>AuGetErrorText</b>, <b>AuSetErrorHandler</b>, <b>AuSetIOErrorHandler</b>, <b>AuSynchronize</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
