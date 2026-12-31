---
title: "tspi_context_getcapability(3)"
name: "tspi_context_getcapability"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_context_getcapability/"
description: "Tspi_Context_GetCapability – provide the capabilities of a TSS Core Service, TSS Service Provider, or TPM."
---

<p>Tspi_Context_GetCapability – provide the capabilities of a TSS Core Service, TSS Service Provider, or TPM.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_Context_GetCapability(TSS_HCONTEXT hContext,          TSS_FLAG capArea,
                                      UINT32       ulSubCapLength,    BYTE*    rgbSubCap,
                                      UINT32*      pulRespDataLength, BYTE**   prgbRespData);</code></pre><h2>DESCRIPTION</h2>
<p><b>TSS_Context_GetCapability</b> provides the capabilities of the TSS Core Service or TSS Service Provider</p> <h2>PARAMETERS</h2> <h3>hContext</h3>
<p>The handle of the context object.</p> <h3>capArea</h3>
<p>Flag indicating the attribute to query.</p> <h3>ulSubCapLength</h3>
<p>The length (in bytes) of the rgbSubCap parameter.</p> <h3>rgbSubCap</h3>
<p>Data indicating the attribute to query.</p> <h3>pulRespDataLength</h3>
<p>Recieves the length (in bytes) of the prgbRespData parameter.</p> <h3>prgbRespData</h3>
<p>On successful completion of the command, this parameter points to a buffer containing the actual data of the specified capability.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_Context_GetCapability</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - <i>hContext</i> is an invalid handle.</small></dt> 
 
<dt><small>TSS_E_BAD_PARAMETER - One of the parameters did not match.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_Context_GetCapability</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b>(none)</b>.</p>
