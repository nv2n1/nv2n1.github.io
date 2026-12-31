---
title: "tspi_tpm_quote(3)"
name: "tspi_tpm_quote"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_quote/"
description: "Tspi_TPM_Quote – retreive a signed set of PCR values."
---

<p>Tspi_TPM_Quote – retreive a signed set of PCR values.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_Quote(TSS_HTPM  hTPM,          TSS_HKEY        hIdentKey,
                          TSS_HPCRS hPcrComposite, TSS_VALIDATION* pValidationData);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_Quote</b> destroys a context by passing in the handle to that context.</p> <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>Handle of the TPM object.</p> <h3>hIdentKey</h3>
<p>Handle of the signature key object.</p> <h3>hPcrComposite</h3>
<p>Handle of the PCR composite object</p> <h3>pValidationData</h3>
<p>Validation data structure [IN] Provide externalData information required to compute the signature. [OUT] On successful completion of the command, the structure provides a buffer containing the validation data and a buffer containing the data the validation data was computed form.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_Quote</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - <i>hTPM</i>, <i>hIdentKey</i> or <i>hPcrComposite</i> is not a valid handle.</small></dt> 
 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_Quote</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b>(none)</b>.</p>
