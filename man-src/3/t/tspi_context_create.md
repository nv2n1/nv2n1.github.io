---
title: "tspi_context_create(3)"
name: "tspi_context_create"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_create/"
description: "Tspi_Context_Create – create a TSP context handle."
---

<p>Tspi_Context_Create – create a TSP context handle.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Context_Create(TSS_HCONTEXT* phContext);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Context_Create</b> creates a handle to a new context object. The context is then used by other API functions to track resources related to it.</p> <h2>PARAMETERS</h2> <h3>phContext</h3>
<p>Receives the handle to the created context object.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Context_Create</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INTERNAL_ERROR - An internal error occurred in the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_Create</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_close/">Tspi_Context_Close</a></b>(3), <b><a href="/docs/linux/man/3-tspi_context_connect/">Tspi_Context_Connect</a></b>(3).</p>
