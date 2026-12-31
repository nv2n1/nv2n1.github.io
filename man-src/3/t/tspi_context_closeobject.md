---
title: "tspi_context_closeobject(3)"
name: "tspi_context_closeobject"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_closeobject/"
description: "Tspi_Context_CloseObject – destroy resources associated with an object handle."
---

<p>Tspi_Context_CloseObject – destroy resources associated with an object handle.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
 TSS_RESULT Tspi_Context_CloseObject(TSS_HCONTEXT hContext, TSS_HOBJECT hObject);</code></pre><h2>DESCRIPTION</h2>
<p><b>TSS_Context_CloseObject</b> destroys the object associated with the object handle. All allocated resources associated within the object are also released.</p> <h2>PARAMETERS</h2> <h3>hContext</h3>
<p>The handle of the context object.</p> <h3>hObject</h3>
<p>The handle of the object to be destroyed.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_Context_CloseObject</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - Either <i>hContext</i> or <i>hObject</i> are invalid handles.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_CloseObject</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_createobject/">Tspi_Context_CreateObject</a></b>(3).</p>
