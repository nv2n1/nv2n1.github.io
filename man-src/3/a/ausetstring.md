---
title: "AuSetString(3)"
name: "ausetstring"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausetstring/"
description: "AuSetString"
---

<h2><b>Name</b></h2>
<p><b>AuSetString</b> - initialize a description string structure</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuSetString(string, type, len, data)
AuString *string; /* RETURN */
int type;
int len;
char *data;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>type</i></dt> 
<dd>Specifies the type. The following types are defined: <b>AuStringLatin1</b> or <b>AuStringCompoundText</b>.</dd> 
<dt><i>len</i></dt> 
<dd>Specifies the length of the data.</dd> 
<dt><i>data</i></dt> 
<dd>Specifies the description data.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSetString</b> initializes an <b>AuString</b> structure.</p> <h2><b>Note</b></h2>
<p><b>AuStringCompoundText</b> might not be supported by the server.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
