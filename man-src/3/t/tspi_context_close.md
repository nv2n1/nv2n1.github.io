---
title: "tspi_context_close(3)"
name: "tspi_context_close"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_close/"
description: "Tspi_Context_Close – destroy a TSP context handle."
---

<p>Tspi_Context_Close – destroy a TSP context handle.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Context_Close(TSS_HCONTEXT hLocalContext);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Context_Close</b> destroys a context by passing in the handle to that context.</p> <h2>PARAMETERS</h2> <h3>hLocalContext</h3>
<p>The handle to the context to be closed.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Context_Close</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - <i>hLocalContext</i> is an invalid handle.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_Close</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_create/">Tspi_Context_Create</a></b>(3), <b><a href="/docs/linux/man/3-tspi_context_connect/">Tspi_Context_Connect</a></b>(3).</p>
