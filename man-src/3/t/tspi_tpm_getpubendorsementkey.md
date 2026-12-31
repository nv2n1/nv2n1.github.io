---
title: "tspi_tpm_getpubendorsementkey(3)"
name: "tspi_tpm_getpubendorsementkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_getpubendorsementkey/"
description: "Tspi_TPM_GetPubEndorsementKey – create a TSS key object from the TPM's public endorsement key"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_GetPubEndorsementKey - create a TSS key object from the TPM's public endorsement key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_GetPubEndorsementKey(TSS_HTPM        hTPM,            TSS_BOOL  fOwnerAuthorized,
                                         TSS_VALIDATION* pValidationData, TSS_HKEY* phEndorsementPubKey);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_GetPubEndorsementKey</b> This function retrieves the public endorsement key (PubEK) from the TPM and creates a TSS key object for it, whose handle is returned in <i>phEndorsementPubKey</i>. Due to the fact that different TPM chips validate the PubEK in different ways, application verification of the PubEK (using a non-NULL <i>pValidationData</i> is <b>broken</b>. Tspi_TPM_GetPubEndorsementKey should be called with a NULL <i>pValidationData</i> parameter to allow the TSS to verify the PubEK itself.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object.</p> <h3>fOwnerAuthorized</h3>
<p>If TRUE, the TPM owner secret must be provided to get the public endorsement key. If FALSE, no TPM owner secret must be provided to get the public endorsement key.</p> <h3>pValidationData</h3>
<p>If non-NULL, the application should set the pValidationData-&gt;rgbExternalData parameter to 20 bytes of random data before calling Tspi_TPM_GetPubEndorsementKey. On successful completion of the command, the structure will provide buffers containing the validation data and the buffer the validation data was computed from.</p> <h3>phEndorsementPubKey</h3>
<p>Receives a handle to a key object representing the TPM's public endorsement key.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_GetPubEndorsementKey</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd> 
<dt><small>TPM_E_DISABLED_CMD</small></dt> 
<dd>Reading of PubEK from TPM has been disabled.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_GetPubEndorsementKey</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_key_getpubkey/">Tspi_Key_GetPubKey</a></b>(3).</p>
