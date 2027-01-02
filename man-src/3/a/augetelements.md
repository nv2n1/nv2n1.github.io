---
title: "AuGetElements(3)"
name: "augetelements"
section: "3"
letter: "a"
url: "/docs/linux/man/3-augetelements/"
description: "AuGetElements"
---

<h2><b>Name</b></h2>
<p><b>AuGetElements</b> - get the elements in a flow</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuElement *AuGetElements(server, flow, clocked, num_elements, status) AuServer *server; AuFlowID flow; AuBool *clocked; /* RETURN */ int *num_elements; /* RETURN */ AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>flow</i></dt> 
<dd>Specifies the ID of the flow to get the elements from.</dd> 
<dt><i>clocked</i></dt> 
<dd>Returns a boolean value that indicates if the flow is clocked.</dd> 
<dt><i>num_elements</i></dt> 
<dd>Returns the number of elements.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuGetElements</b> returns the list of elements comprising <i>flow</i> or NULL, with <i>num_elements</i> set to 0, if there was an error. Use <b>AuFreeElements</b> to free this list when nolonger needed.</p> <h2><b>Errors</b></h2>
<p><b>AuBadFlow</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSetElements</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
