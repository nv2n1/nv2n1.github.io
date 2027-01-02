---
title: "AuFormatToDefine(3)"
name: "auformattodefine"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auformattodefine/"
description: "AuFormatToDefine"
---

<h2><b>Name</b></h2>
<p><b>AuFormatToDefine</b> - return the C-preprocess define for a format.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
char *AuFormatToDefine(format)
unsigned int format;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>format</i></dt> 
<dd>Specifies an audio data format.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuFormatToDefine</b> returns the C-preprocessor define for <i>format</i> or &quot;unknown&quot; if <i>format</i> isn't valid.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuFormatToString</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
