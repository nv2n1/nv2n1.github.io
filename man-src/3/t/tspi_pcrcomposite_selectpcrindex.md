---
title: "tspi_pcrcomposite_selectpcrindex(3)"
name: "tspi_pcrcomposite_selectpcrindex"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_pcrcomposite_selectpcrindex/"
description: "Tspi_PcrComposite_SelectPcrIndex- select a PCR index inside a PCR composite object."
---

<p>Tspi_PcrComposite_SelectPcrIndex- select a PCR index inside a PCR composite object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_PcrComposite_SelectPcrIndex(TSS_HPCRS hPcrComposite, UINT32 ulPcrIndex);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_PcrComposite_SelectPcrIndex</b> selects a PCR index inside a PCR composite object. The PCR composite object must be created withthe function Tspi_Context_CreateObject(). An exampled for the usage is the selection of PCR registeres before calling Tspi_TPM_Quote().</p> <h2>PARAMETERS</h2> <h3>hPcrComposite</h3>
<p>Handle of the PCR composite object instance where the index should be selected.</p> <h3>ulPcrIndex</h3>
<p>This parameter indicates the index of the PCR to select.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_PcrComposite_SelectPcrIndex</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - Either <i>hPcrComposite</i> or <i>ulPcrIndex</i> is an invalid handle.</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_PcrComposite_SelectPcrIndex</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_quote/">Tspi_TPM_Quote</a></b>(3), <b><a href="/docs/linux/man/3-tspi_pcrcomposite_setpcrvalue/">Tspi_PcrComposite_SetPcrValue</a></b>(3), <b><a href="/docs/linux/man/3-tspi_pcrcomposite_getpcrvalue/">Tspi_PcrComposite_GetPcrValue</a></b>(3).</p>
