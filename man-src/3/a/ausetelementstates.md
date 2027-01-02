---
title: "AuSetElementStates(3)"
name: "ausetelementstates"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausetelementstates/"
description: "AuSetElementStates"
---

<h2><b>Name</b></h2>
<p><b>AuSetElementStates</b> - set the state of elements in a flow</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>void AuSetElementStates(server, num_states, states, status) AuServer *server; int num_states; AuElementStates *states; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>num_states</i></dt> 
<dd>Specifies the number of element states.</dd> 
<dt><i>states</i></dt> 
<dd>Specifies the list of element states to use.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSetElementStates</b> changes the states of those elements in those flows specified in <i>states</i>.</p> <h2><b>Note</b>S</h2>
<p>Attempting to set the state of non-component elements (AddConstant, Bundle, ExportMonitor, MultiplyConstant, and Sum) will result in an error.</p> <h2><b>Errors</b></h2>
<p><b>AuBadFlow</b>, <b>AuBadElement</b>, <b>AuBadAlloc</b>, <b>AuBadLength</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuGetElementStates</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
