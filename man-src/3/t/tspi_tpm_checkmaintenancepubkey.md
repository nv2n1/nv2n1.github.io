---
title: "tspi_tpm_checkmaintenancepubkey(3)"
name: "tspi_tpm_checkmaintenancepubkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_checkmaintenancepubkey/"
description: "Tspi_TPM_CheckMaintenancePubKey- check the public maintenance key"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_CheckMaintenancePubKey- check the public maintenance key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_CheckMaintenancePubKey(TSS_HTPM        hTPM, TSS_HKEY hMaintenanceKey,
                                           TSS_VALIDATION* pValidationData);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_CheckMaintenancePubKey</b> checks the public maintenance key. If <i>hMaintenanceKey</i> is NULL, then <i>pValidationData</i> must not be NULL; the caller has to proof the digest on its own. If <i>hMaintenanceKey</i> is not NULL, then <i>pValidationData</i> must be NULL; the TSS service provider proofs the digest got internally from the TPM. The key information required for proofing the public maintenance key must be set in the key object by Tspi_SetAttribData before this method is called. <b>This function is</b> <b>not yet implemented</b>.</p> <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>Handle of the TPM object</p> <h3>hMaintenanceKey</h3>
<p>Handle of the maintenance key object</p> <h3>pValidationData</h3>
<p>Validation data structure. [IN] Provide externalData information required to compute the signature. [OUT] On successful completion of the ocmmand, the structure provides a buffer containing the validation data and a buffer containing the data the validation data was computed from.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_CheckMaintenancePubKey</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.</dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.</dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more of the parameters is incorrect.</dd> 
<dt><small>TSS_E_NOTIMPL</small></dt> 
<dd>The command is not implemented.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_CheckMaintenancePubKey</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_loadmaintenancepubkey/">Tspi_TPM_LoadMaintenancePubKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_tpm_createmaintenancearchive/">Tspi_TPM_CreateMaintenanceArchive</a></b>(3), <b><a href="/docs/linux/man/3-tspi_tpm_killmaintenancefeature/">Tspi_TPM_KillMaintenanceFeature</a></b>(3).</p>
