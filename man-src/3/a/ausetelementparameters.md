---
title: "AuSetElementParameters(3)"
name: "ausetelementparameters"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausetelementparameters/"
description: "AuSetElementParameters"
---

<h2><b>Name</b></h2>
<p><b>AuSetElementParameters</b> - set the parameters of elements in a flow</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>void AuSetElementParameters(server, num_parameters, parameters, status) AuServer *server; int num_parameters; AuElementParameters *parameters; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>num_parameters</i></dt> 
<dd>Specifies the number of parameters.</dd> 
<dt><i>parameters</i></dt> 
<dd>Specifies a list which give the flow, element number and parameters of the elements to change.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSetElementParameters</b> changes those element parameters that can be changed dynamically. Changes in element types is not allowed.</p>
<p>There isn't any way to specify only one parameter of a multi-parameter element, so all the element's parameters should be set.</p> <h2><b>Note</b></h2>
<p>Attempts to change non-existant parameters will be silently ignored.</p> <h2><b>Errors</b></h2>
<p><b>AuBadFlow</b>, <b>AuBadElement</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuGetElementParameters</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
