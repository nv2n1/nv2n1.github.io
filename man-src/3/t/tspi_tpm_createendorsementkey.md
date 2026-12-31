---
title: "tspi_tpm_createendorsementkey(3)"
name: "tspi_tpm_createendorsementkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_createendorsementkey/"
description: "Tspi_TPM_CreateEndorsementKey – create the endorsement key"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_CreateEndorsementKey - create the endorsement key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_CreateEndorsementKey(TSS_HTPM        hTPM, TSS_HKEY hKey,
                                         TSS_VALIDATION* pValidationData);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_CreateEndorsementKey</b> creates an endorsement key. <b>This function is currently not implemented</b>. Before this method is called, the key information for creating the key must be set in the key object by <i>Tspi_SetAttribData</i>. On return, the public endorsement key can be retrieved by <i>Tspi_GetAttribData</i> from the key object.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object.</p> <h3>hKey</h3>
<p>The <i>hKey</i> parameter is the handle of the key specifying the attributes of the endorsement key to create.</p> <h3>pValidationData</h3>
<p>The <i>pValidationData</i> parameter is a validation data structure. It provides external information required to compute the signature. Once the command is completed, the structure provides a buffer containing the validation data and a buffer containing the data the validation data was computed from.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_CreateEndorsementKey</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> or <i>hKey</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_CreateEndorsementKey</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_getpubendorsementkey/">Tspi_TPM_GetPubEndorsementKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_key_getpubkey/">Tspi_Key_GetPubKey</a></b>(3).</p>
