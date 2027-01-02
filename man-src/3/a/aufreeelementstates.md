---
title: "AuFreeElementStates(3)"
name: "aufreeelementstates"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aufreeelementstates/"
description: "AuFreeElementStates"
---

<h2><b>Name</b></h2>
<p><b>AuFreeElementStates</b> - free the memory used by lists of flow element states</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
void AuFreeElementStates(server, num_states, states)
AuServer *server;
int num_states;
AuElementState *states;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>num_states</i></dt> 
<dd>Specifies the number of elements states to free.</dd> 
<dt><i>states</i></dt> 
<dd>Specifies a list of element states returned by <b>AuGetElementStates</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuFreeElements</b> frees the memory allocated by <b>AuGetElementStates</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
