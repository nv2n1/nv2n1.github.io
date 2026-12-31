---
title: "tspi_context_freememory(3)"
name: "tspi_context_freememory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_freememory/"
description: "Tspi_Context_FreeMemory – Free allocated memory for a given context."
---

<p><br/>
TCG Software Stack Developers Reference
</p><h2>NAME</h2>
<p>Tspi_Context_FreeMemory - Free allocated memory for a given context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Context_FreeMemory(TSS_HCONTEXT hContext, BYTE* rgbMemory);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Context_FreeMemory</b> frees memory allocated by the TSS Service Provider on a per-context basis. This should be used before Tspi_Context_Close is called, to avoid memory leaks.</p>
 <h2>PARAMETERS</h2> <h3>hContext</h3>
<p>The <i>hContext</i> parameter is the handle to the local context.</p> <h3>rgbMemory</h3>
<p>The <i>rgbMemory</i> parameter is a pointer to the memory block to be freed. If this is NULL, all memory blocks bound to the context are freed.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Context_FreeMemory</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hContext</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_FreeMemory</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_create/">Tspi_Context_Create</a></b>(3), <b><a href="/docs/linux/man/3-tspi_context_close/">Tspi_Context_Close</a></b>(3).</p>
