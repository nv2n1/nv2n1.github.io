---
title: "AuDefineToFormat(3)"
name: "audefinetoformat"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audefinetoformat/"
description: "AuDefineToFormat"
---

<h2><b>Name</b></h2>
<p><b>AuDefineToFormat</b> - return the format specified by a C-preprocessor define.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
int AuDefineToFormat(define)
char *define;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>define</i></dt> 
<dd>Specifies the C-preprocessor define.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuDefineToFormat</b> returns the format specified by <i>define</i> or -1 if <i>define</i> isnt valid.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuFormatToDefine</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
