---
title: "tspi_getattribuint32(3)"
name: "tspi_getattribuint32"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_getattribuint32/"
description: "Tspi_GetAttribUint32 – get the value of particular attribute associated with a given class or object"
---

<p><br/>
TCG Software Stack Developers Reference
</p><h2>NAME</h2>
<p>Tspi_GetAttribUint32 - get the value of particular attribute associated with a given class or object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_GetAttribUint32(TSS_HOBJECT hObject, TSS_FLAG attribFlag,
                                TSS_FLAG    subFlag, UINT32*  pulAttrib); </code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_GetAttribUint32</b> returns a specified uint32 attribute associated with a given class or object. In order to use this command, you must first create an object and then find the attributes you wish to set.</p>
 <h2>PARAMETERS</h2> <h3>hObject</h3>
<p>The <i>hObject</i> parameter is the handle of the object to retrieve the attribute from.</p> <h3>attribFlag</h3>
<p>The <i>attribFlag</i> parameter indicates the specific attribute to query.</p> <h3>subFlag</h3>
<p>The <i>subFlag</i> parameter also indicates the specific attribute to query.</p> <h3>pulAttrib</h3>
<p>The <i>pulAttrib</i> parameter is a pointer to the location where the attribute value is returned.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_GetAttribUint32</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hObject</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INVALID_ATTRIB_FLAG</small></dt> 
<dd><i>attribFlag</i> is incorrect.  </dd> 
<dt><small>TSS_E_INVALID_ATTRIB_SUBFLAG</small></dt> 
<dd><i>subFlag</i> is incorrect.  </dd> 
<dt><small>TSS_E_INVALID_ATTRIB_DATA</small></dt> 
<dd><i>pulAttrib</i> is incorrect.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_GetAttribUint32</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_getattribdata/">Tspi_GetAttribData</a></b>(3), <b><a href="/docs/linux/man/3-tspi_setattribuint32/">Tspi_SetAttribUint32</a></b>(3), <b><a href="/docs/linux/man/3-tspi_setattribdata/">Tspi_SetAttribData</a></b>(3).</p>
