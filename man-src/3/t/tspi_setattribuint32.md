---
title: "tspi_setattribuint32(3)"
name: "tspi_setattribuint32"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_setattribuint32/"
description: "Tspi_SetAttribUint32 – set a 32bit attribute associated with a given class or object"
---

<p><br/>
TCG Software Stack Developers Reference
</p><h2>NAME</h2>
<p>Tspi_SetAttribUint32 - set a 32bit attribute associated with a given class or object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_SetAttribUint32(TSS_HOBJECT hObject, TSS_FLAG attribFlag,
                                TSS_FLAG    subFlag, UINT32   ulAttrib); </code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_SetAttribUint32</b> sets a uint32 attribute associated with a given class or object. In order to use this command, you must first create an object and then find the attributes you wish to set.</p>
 <h2>PARAMETERS</h2> <h3>hObject</h3>
<p>The <i>hObject</i> parameter is the handle of the object or class whose attributes are being set. Note that this is any object handler - context, policy, TPM, key, hash, etc.</p> <h3>attribFlag</h3>
<p>The <i>attribFlag</i> parameter indicates the specific attribute to be set.</p> <h3>subFlag</h3>
<p>The <i>subFlag</i> parameter also indicates the specific attribute to be set.</p> <h3>ulAttrib</h3>
<p>The <i>ulAttrib</i> parameter is the value that the specified attribute will be set to.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_SetAttribUint32</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hObject</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INVALID_ATTRIB_FLAG</small></dt> 
<dd><i>attribFlag</i> is incorrect.  </dd> 
<dt><small>TSS_E_INVALID_ATTRIB_SUBFLAG</small></dt> 
<dd><i>subFlag</i> is incorrect.  </dd> 
<dt><small>TSS_E_INVALID_ATTRIB_DATA</small></dt> 
<dd><i>ulAttrib</i> is incorrect.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_SetAttribUint32</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_getattribuint32/">Tspi_GetAttribUint32</a></b>(3), <b><a href="/docs/linux/man/3-tspi_setattribdata/">Tspi_SetAttribData</a></b>(3), <b><a href="/docs/linux/man/3-tspi_getattribdata/">Tspi_GetAttribData</a></b>(3).</p>
