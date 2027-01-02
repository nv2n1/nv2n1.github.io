---
title: "AuStringToWaveForm(3)"
name: "austringtowaveform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-austringtowaveform/"
description: "AuStringToWaveForm"
---

<h2><b>Name</b></h2>
<p><b>AuStringToWaveForm</b> - return the wave form described by string.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
int AuStringToWaveForm(string)
char *string;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>string</i></dt> 
<dd>Specifies the description of the wave form.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuStringToWaveForm</b> returns the numeric value of <i>string</i> or -1 if it isn't recognized.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuWaveFromToString</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
