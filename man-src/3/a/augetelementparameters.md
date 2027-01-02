---
title: "AuGetElementParameters(3)"
name: "augetelementparameters"
section: "3"
letter: "a"
url: "/docs/linux/man/3-augetelementparameters/"
description: "AuGetElementParameters"
---

<h2><b>Name</b></h2>
<p><b>AuGetElementParameters</b> - get the parameters of elements in a flow</p> <h2>SYNTAX</h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p><b>AuBool</b> <b>AuGetElementParameters</b>(<i>server</i>, <i>num_parameters</i>, <i>parameters</i>, <i>status</i>) <br/> <b>AuServer</b> *<i>server</i>; <br/> int <i>num_parameters</i>; <br/> <b>AuElementParameters</b> *<i>parameters</i>; /* <b>RETURN</b> */ <br/> <b>AuStatus</b> *<i>status</i>; /* <b>RETURN</b> */</p> <h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>num_parameters</i></dt> 
<dd>Specifies the number of element parameters to return.</dd> 
<dt><i>states</i></dt> 
<dd>Specifies a list of <b>AuElementParameters</b> structures which indicate the flow and element number of the elements to return the parameters from.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>Not implemented</b>.</p> <h2><b>Errors</b></h2>
<p><b>AuBadFlow</b>, <b>AuBadLenght</b>, <b>AuBadAlloc</b>, <b>AuBadElement</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSetElementParameters</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
