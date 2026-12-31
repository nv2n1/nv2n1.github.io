---
title: "tspi_getattribdata(3)"
name: "tspi_getattribdata"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_getattribdata/"
description: "Tspi_GetAttribData – get a non 32bit attribute of the object."
---

<p>Tspi_GetAttribData – get a non 32bit attribute of the object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_GetAttribData(TSS_HOBJECT hObject, TSS_FLAG attribFlag,
                              TSS_FLAG    subFlag, UINT32*  pulAttribDataSize,
                              BYTE**      prgbAttribData);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_GetAttribData</b> is used to get the value of a particular attribute associated iwth a particular object where that attribute does not happen to be a UINT32. The structure and size of the attribute data depends on the attribute.</p> <h2>PARAMETERS</h2> <h3>hObject</h3>
<p>Handle of the object where to retrieve the attribute.</p> <h3>attribFlag</h3>
<p>Flag indicating the attribute to query.</p> <h3>subFlag</h3>
<p>Sub flag indicating the attribute to query.</p> <h3>pulAttribDataSize</h3>
<p>Recieves the length (in bytes) of the prgbAttribData parameter.</p> <h3>prgbAttribData</h3>
<p>On successful completion of the command, this parameter points to a buffer containing the actual data of the specified attribute.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_GetAttribData</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - Either <i>hObject</i>, <i>attribFlag</i>, or <i>subFlag</i> are invalid.</small></dt> 
 
<dt><small>TSS_E_ATTRIB_FLAG</small></dt> 
 
<dt><small>TSS_E_ATTRIB_SUBFLAG</small></dt> 
 
<dt><small>TSS_E_ATTRIB_DATA</small></dt> 
 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_GetAttribData</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_setattribdata/">Tspi_SetAttribData</a></b>(3).</p>
