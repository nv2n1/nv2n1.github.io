---
title: "AuFreeElements(3)"
name: "aufreeelements"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aufreeelements/"
description: "AuFreeElements"
---

<h2><b>Name</b></h2>
<p><b>AuFreeElements</b> - free the memory used by lists of flow elements</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
void AuFreeElements(server, num_elements, elements)
AuServer *server;
int num_elements;
AuElement *elements;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>num_elements</i></dt> 
<dd>Specifies the number of elements to free.</dd> 
<dt><i>elements</i></dt> 
<dd>Specifies a list of elements returned by <b>AuGetElements</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuFreeElements</b> frees the memory allocated by <b>AuGetElements</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
