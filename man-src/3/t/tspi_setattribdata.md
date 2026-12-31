---
title: "tspi_setattribdata(3)"
name: "tspi_setattribdata"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_setattribdata/"
description: "Tspi_SetAttribData – set a non 32bit attribute of an object."
---

<p>Tspi_SetAttribData – set a non 32bit attribute of an object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_SetAttribData(TSS_HOBJECT hObject, TSS_FLAG attribFlag,
                              TSS_FLAG    subFlag, UINT32   ulAttribDataSize,
                              BYTE*       rgbAttribData);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_SetAttribData</b> sets the attributes associated with a given class of object that aren't UINT32. The structure and size of hte attribute data depends on the attribute.</p> <h2>PARAMETERS</h2> <h3>hObject</h3>
<p>Handle of the object where the attribute is to be set.</p> <h3>attribFlag</h3>
<p>Flag indicating the attribute to set.</p> <h3>subFlag</h3>
<p>Sub flag indicating the attribute to set</p> <h3>ulAttribDataSize</h3>
<p>Supplies the length (in bytes) of the rgbAttribData.</p> <h3>rgbAttribData</h3>
<p>Pointer to the actual data which is to be set for the specified attribute.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_SetAttribData</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - <i>hObject</i> is an invalid parameter.</small></dt> 
 
<dt><small>TSS_E_ATTRIB_FLAG - <i>attribFlag</i> is an invalid parameter.</small></dt> 
 
<dt><small>TSS_E_ATTRIB_SUBFLAG - <i>subFlag</i> is an invalid parameter.</small></dt> 
 
<dt><small>TSS_E_ATTRIB_DATA - <i>rgbAttribData</i> is an invalid parameter.</small></dt> 
 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_SetAttribData</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_getattribdata/">Tspi_GetAttribData</a></b>(3).</p>
