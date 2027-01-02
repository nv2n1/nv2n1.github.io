---
title: "AuElementParameters(3)"
name: "auelementparameters"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auelementparameters/"
description: "AuElementParameters"
---

<h2><b>Name</b></h2>
<p><b>AuElementParameters</b> - element parameters structure</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p>typedef struct _AuElementParameters <br/> { <br/> <b>AuFlowID</b> <i>flow</i>; <br/> unsigned char <i>element_num</i>; <br/> unsigned char <i>num_parameters</i>; <br/> unsigned short <i>pad</i>; <br/> <b>AuInt32</b> <i>parameters</i>[<b>AU_MAX_PARMS</b>]; <br/> }<b>AuElementParameters</b>;</p> <h2><b>Members</b></h2>
<dl> 
<dt><i>flow</i></dt> 
<dd>Specifies the ID of the flow.</dd> 
<dt><i>element_num</i></dt> 
<dd>Specifies the index of the element.</dd> 
<dt><i>num_parameters</i></dt> 
<dd>Specifies the number of parameters.</dd> 
<dt><i>parameters</i></dt> 
<dd>Specifies an array containing the element parameters.</dd>
</dl> <h2><b>Description</b></h2>
<p>The <b>AuElementParameters</b> structure is used to access those element parameters that can be changed dynamically.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuGetElementParameters</b>, <b>AuSetElementParameters</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
