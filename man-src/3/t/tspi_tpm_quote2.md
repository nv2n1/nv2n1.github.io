---
title: "tspi_tpm_quote2(3)"
name: "tspi_tpm_quote2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_quote2/"
description: "Tspi_TPM_Quote2 – retreive a signed set of PCR values with a more complete view than Tspi_TPM_Quote."
---

<p>Tspi_TPM_Quote2 – retreive a signed set of PCR values with a more complete view than Tspi_TPM_Quote.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_Quote2(TSS_HTPM  hTPM,          TSS_HKEY        hIdentKey,
                          TSS_BOOL   fAddVersion,     TSS_HPCRS   hPcrComposite,
                          TSS_VALIDATION* pValidationData, UINT32* versionInfoSize,
                          BYTE**  versionInfo);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_Quote2</b> quotes a TCG system, providing the requestor with a more complete view of the current platform configuration, than <b>Tspi_TPM_Quote</b>.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>Handle of the TPM object.</p> <h3>hIdentKey</h3>
<p>Handle of the signature key object.</p> <h3>fAddVersion</h3>
<p>If TRUE, the TPM version is added to the output. If FALSE, the TPM version isn't added to the output.</p> <h3>hPcrComposite</h3>
<p>Handle of the PCR composite object, which contains the PCRs to be quoted.</p> <h3>pValidationData</h3>
<p>Validation data structure [IN] Provide externalData information required to compute the signature. [OUT] On successful completion of the command, the structure provides a buffer containing the validation data and a buffer containing the data the validation data was computed form.</p> <h3>versionInfoSize</h3>
<p>The size of the bytestream returned by versionInfo. If the <i>fAddVersion</i> is False this is zero.</p> <h3>versionInfo</h3>
<p>The version information returned as a byte stream reflecting the data in TSS_CAP_VERSION_INFO if the fAddVersion is TRUE. Else it's NULL.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_Quote</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE - <i>hTPM</i>, <i>hIdentKey</i> or <i>hPcrComposite</i> is not a valid handle.</small></dt> 
 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR - An error occurred internal to the TSS.</small></dt> 

</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_Quote2</b> conforms to the Trusted Computing Group Software Specification version 1.2</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_quote/">Tspi_TPM_Quote</a></b>(3).</p>
