---
title: "AuGetElementStates(3)"
name: "augetelementstates"
section: "3"
letter: "a"
url: "/docs/linux/man/3-augetelementstates/"
description: "AuGetElementStates"
---

<h2><b>Name</b></h2>
<p><b>AuGetElementStates</b> - get the state of elements in a flow</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuElementState *AuGetElementStates(server, num_states, states, status) AuServer *server; int *num_states; /* SEND and RETURN */ AuElementState *states; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>num_states</i></dt> 
<dd>Specifies the number of element states in <i>states</i> and returns the number of element states actually returned.</dd> 
<dt><i>states</i></dt> 
<dd>Specifies the list of <b>AuElementState</b> structures indicating the flow and element number of the elements to return the state of.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuGetElementStates</b> returns a list of element states, or NULL, with num_states set to 0, if there was an error. Use <b>AuFreeElementStates</b> to free this list when nolonger needed.</p> <h2>NOTES</h2>
<p>Attempting to get the state of a non-component element (AddConstant, Bundle, ExportMonitor, MultiplyConstant, and Sum) will result in an error.</p> <h2><b>Errors</b></h2>
<p><b>AuBadFlow</b>, <b>AuBadLength</b>, <b>AuBadAlloc</b>, <b>AuBadElement</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSetElementStates</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
