---
title: "tspi_tpm_getcapability(3)"
name: "tspi_tpm_getcapability"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_getcapability/"
description: "Tspi_TPM_GetCapability – get information on the capabilities of the TPM"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_GetCapability - get information on the capabilities of the TPM</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_GetCapability(TSS_HTPM hTPM,              TSS_FLAG capArea,
                                  UINT32   ulSubCapLength,    BYTE*    rgbSubCap, 
                                  UINT32*  pulRespDataLength, BYTE**   prgbRespData);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_GetCapability</b> gets information on various capabilities of the TPM. This command can be used to learn how many PCRs the TPM supports, etc.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object.</p> <h3>capArea</h3>
<p>The <i>capArea</i> parameter is the flag indicating the attribute to query. Possible values are:</p> <h3>ulSubCapLength</h3>
<p>The <i>ulSubCapLength</i> parameter is the length in bytes of the <i>rgbSubCap</i> parameter.</p> <h3>rgbSubCap</h3>
<p>The <i>rgbSubCap</i> parameter is the data indicating the attribute to query. Possible values are:</p> <h3>pulRespDataLength</h3>
<p>The <i>pulRespDataLength</i> parameter is the length in bytes of the <i>prgbRespData</i> parameter.</p> <h3>prgbRespData</h3>
<p>The <i>prgbRespData</i> parameter receives a pointer to the actual data of the specified attribute.</p>
 <h2>NOTES</h2>
<p>The following Capability Areas and Sub-Capability Areas are supported by 1.1 TSS's:</p>
<p><b>TSS_TPMCAP_ORD</b> - query whether an ordinal is supported by the TPM. <br/> subCaps: TPM_ORD_* (see tcpa_literals.h)</p>
<p><b>TSS_TPMCAP_FLAG</b> - query for the volatile and non-volatile flags inside the TPM. (Must be owner authorized). In this case, the 2 UINT32 values will be returned concatenated together in prgbRespData. <br/> subCaps: ignored.</p>
<p><b>TSS_TPMCAP_ALG</b> - query whether an algorithm is supported by the TPM. <br/> subCaps: TSS_ALG_RSA <br/> TSS_ALG_DES <br/> TSS_ALG_3DES <br/> TSS_ALG_SHA <br/> TSS_ALG_HMAC <br/> TSS_ALG_AES</p>
<p><b>TSS_TPMCAP_PROPERTY</b> - query a property of the TPM. <br/> subCaps: TSS_TPMCAP_PROP_PCR <br/> TSS_TPMCAP_PROP_DIR <br/> TSS_TPMCAP_PROP_MANUFACTURER <br/> TSS_TPMCAP_PROP_SLOTS</p>
<p><b>TSS_TPMCAP_VERSION</b> - get the TSS_VERSION structure tha identifies the TPM. <br/> subCaps: ignored.</p>

 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_GetCapability</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_GetCapability</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b>Tspi_TPM_GetCapabilitySigned</b>(3), <b><a href="/docs/linux/man/3-tspi_tpm_getevent/">Tspi_TPM_GetEvent</a></b>(3).</p>
