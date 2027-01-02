---
title: "AuFormatToString(3)"
name: "auformattostring"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auformattostring/"
description: "AuFormatToString"
---

<h2><b>Name</b></h2>
<p><b>AuFormatToString</b> - get the name of a format.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
char *AuFormatToString(format)
unsigned int format;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>format</i></dt> 
<dd>Specifies the audio data format. Currently, the following formats are defined: <b>AuFormatULAW8</b>, <b>AuFormatLinearUnsigned8</b>, <b>AuFormatLinearSigned8</b>, <b>AuFormatLinearSigned16MSB</b>, <b>AuFormatLinearUnsigned16MSB</b>, <b>AuFormatLinearSigned16LSB</b>, and <b>AuFormatLinearUnsigned16LSB</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuFormatToString</b> returns the name of <i>format</i> or &quot;Unknown&quot; if <i>format</i> is not recognized.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuStringToFormat</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
