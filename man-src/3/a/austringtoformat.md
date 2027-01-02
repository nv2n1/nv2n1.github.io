---
title: "AuStringToFormat(3)"
name: "austringtoformat"
section: "3"
letter: "a"
url: "/docs/linux/man/3-austringtoformat/"
description: "AuStringToFormat"
---

<h2><b>Name</b></h2>
<p><b>AuStringToFormat</b> - return the format described by string.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
int AuStringToFormat(string)
char *string;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>string</i></dt> 
<dd>Specifies the string description of the audio data format.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuStringToFormat</b> returns the numeric value of the audio data format described by <i>string</i> or -1 if <i>string</i> is not recognized.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuFormatToString</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
