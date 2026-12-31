---
title: "tspi_tpm_collateidentityrequest(3)"
name: "tspi_tpm_collateidentityrequest"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_collateidentityrequest/"
description: "Tspi_TPM_CollateIdentityRequest – Gets all the informatin necessary to send to a trusted third party (TTP), repartory to asking the TTP to create a certificate for identity."
---

<p>Tspi_TPM_CollateIdentityRequest – Gets all the informatin necessary to send to a trusted third party (TTP), repartory to asking the TTP to create a certificate for identity.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_CollateIdentityRequest(TSS_HTPM hTPM,                     TSS_HKEY         hKeySRK,
                                           TSS_HKEY hCAPPubKey,
                                           UINT32   ulIdentityLabelData,      BYTE*            rgbIdentityLabelData,
                                           TSS_HKEY hIdentityKey,             TSS_ALGORITHM_ID algid,
                                           UINT32*  pulTCPAIdentityReqLength, BYTE**           prgbTCPAIdentityReq);</code></pre><h2>DESCRIPTION</h2>
<p><b>TSS_TPM_CollateIdentityRequest</b> creates an identity key, binds it to the label and returns a certificate request package. The privacty CA requires this certificate request to attest the identity key.</p>
<p>Only the Owner of the TPM has the privledge of creating a TPM identity key.</p>
<p>The symmetric session key is required to provide confidentiality of the &quot;TCPA_IDENTITY_REQ&quot; data structure, which should be sent to the Privacy CA chosen by the owner.</p> <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>Handle of the TPM object.</p> <h3>hKeySRK</h3>
<p>Handle to the key object representing the Storage Root Key</p> <h3>hCAPubKey</h3>
<p>Handle to the key object representing the public key of the CA which signs the certificate of the created identity key.</p> <h3>ulIdentityLabelLength</h3>
<p>Supplies the length (in bytes) of the rgbIdentityLabelData parameter</p> <h3>rgbLabelData</h3>
<p>Pointer to a memory block containing the identity label, which should be a UNICODE string</p> <h3>hIdentityKey</h3>
<p>Handle to the identity key object</p> <h3>algid</h3>
<p>The type of symmetric algorithm touse as required by the Enhanced CA.</p> <h3>pulTCPAIdentityReqLength</h3>
<p>Recieves the length (in bytes) of the prgbTCPAIdentityReq parameter</p> <h3>prgbTCPAIdentyReq</h3>
<p>Pointer to the memory block containing the certicficate request structure.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_CollateIdentityRequest</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd>Either <b>hTPM</b> or <b>hKeySRK</b> or <b>hCAPubKey</b> is not a valid handle.</dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An error occurred internal to the TSS.</dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_CollateIdentityRequest</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_loadkeybyuuid/">Tspi_Context_LoadKeyByUUID</a></b>(3).</p>
