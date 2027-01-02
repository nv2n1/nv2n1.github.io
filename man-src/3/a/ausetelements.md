---
title: "AuSetElements(3)"
name: "ausetelements"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausetelements/"
description: "AuSetElements"
---

<h2><b>Name</b></h2>
<p><b>AuSetElements</b> - set elements in a flow</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>void AuSetElements(server, flow, clocked, num_elements, elements, status) AuServer *server; AuFlowID flow; AuBool clocked; int num_elements; AuElement *elements; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>flow</i></dt> 
<dd>Specifies the ID of the flow to set elements in.</dd> 
<dt><i>clocked</i></dt> 
<dd>Specifies if the flow is clocked.</dd> 
<dt><i>num_elements</i></dt> 
<dd>Specifies the number of elements.</dd> 
<dt><i>elements</i></dt> 
<dd>Specifies the list of elements to use.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSetElements</b> is used to set the elements in <i>flow</i>.</p> <h2><b>Note</b></h2>
<p>Unclocked flows (Specifying a value of <b>AuFalse</b> for <i>clocked</i>) are not implemented.</p> <h2><b>Errors</b></h2>
<p><b>AuBadFlow</b>, <b>AuBadLength</b>, <b>AuBadElement</b>, <b>AuBadAlloc</b>, <b>AuBadValue</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuGetElements</b>, <b>AuSetElementParameters</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
