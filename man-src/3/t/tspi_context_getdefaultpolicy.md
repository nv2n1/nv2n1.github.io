---
title: "tspi_context_getdefaultpolicy(3)"
name: "tspi_context_getdefaultpolicy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_getdefaultpolicy/"
description: "Tspi_Context_GetDefaultPolicy – Get a handle to the default policy object of a given context."
---

<p><br/>
TCG Software Stack Developers Reference
</p><h2>NAME</h2>
<p>Tspi_Context_GetDefaultPolicy - Get a handle to the default policy object of a given context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Context_GetDefaultPolicy(TSS_HCONTEXT hContext, TSS_HPOLICY *phPolicy); </code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_Context_GetDefaultPolicy</b> determines what policy is used by all of the keys in a given context.</p>
 <h2>PARAMETERS</h2> <h3>hContext</h3>
<p>The <i>hContext</i> parameter is the handle of the context object.</p> <h3>phPolicy</h3>
<p>The <i>phPolicy</i> parameter receives the handle of the default policy object bound to the context.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_Context_GetDefaultPolicy</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hContext</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_GetDefaultPolicy</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_create/">Tspi_Context_Create</a></b>(3), <b><a href="/docs/linux/man/3-tspi_context_connect/">Tspi_Context_Connect</a></b>(3), <b><a href="/docs/linux/man/3-tspi_context_freememory/">Tspi_Context_FreeMemory</a></b>(3), <b><a href="/docs/linux/man/3-tspi_context_close/">Tspi_Context_Close</a></b>(3).</p>
