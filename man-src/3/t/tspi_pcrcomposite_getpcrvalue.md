---
title: "tspi_pcrcomposite_getpcrvalue(3)"
name: "tspi_pcrcomposite_getpcrvalue"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_pcrcomposite_getpcrvalue/"
description: "Tspi_PcrComposite_GetPcrValue – get the digest value of a given PCR index inside a PCR composite object."
---

<p>Tspi_PcrComposite_GetPcrValue – get the digest value of a given PCR index inside a PCR composite object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_PcrComposite_GetPcrValue(TSS_HPCRS hPcrComposite,    UINT32 ulPcrIndex,
                                         UINT32*   ulPcrValueLength, BYTE** rgbPcrValue);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_PcrComposite_GetPcrValue</b> returns the digest value of a given PCR index inside a PCR composite object.</p> <h2>PARAMETERS</h2> <h3>hPcrComposite</h3>
<p>Handle of the PCR composite object instance where a PCR value should be returned.</p> <h3>ulPcrIndex</h3>
<p>This parameter indicates the index of the PCR to read.</p> <h3>ulPcrValueLength</h3>
<p>The length (in bytes) of the rgbPcrValue parameter.</p> <h3>rgbPcrValue</h3>
<p>After successful completion this parameter recieves a pointer to the memory block containing the PCR value of the PCR indicated by ulPcrIndex.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_PcrComposite_GetPcrValue</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - Either <i>hPcrComposite</i> or <i>ulPcrIndex</i> is an invalid parameter.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_PcrComposite_GetPcrValue</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_pcrcomposite_selectpcrindex/">Tspi_PcrComposite_SelectPcrIndex</a></b>(3), <b><a href="/docs/linux/man/3-tspi_pcrcomposite_setpcrvalue/">Tspi_PcrComposite_SetPcrValue</a></b>(3).</p>
