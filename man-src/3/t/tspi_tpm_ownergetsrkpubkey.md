---
title: "tspi_tpm_ownergetsrkpubkey(3)"
name: "tspi_tpm_ownergetsrkpubkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_ownergetsrkpubkey/"
description: "Tspi_TPM_OwnerGetSRKPubKey – get public key of the SRK"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_OwnerGetSRKPubKey - get public key of the SRK</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_OwnerGetSRKPubKey(TSS_HTPM hTPM,
                                      UINT32*  pulPubKeyLength,
                                      BYTE**   prgbPubKey);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_OwnerGetSRKPubKey</b> returns the public key of the key object using owner authorization. This can only be used on 1.2 TPMs, and only to return the public key of the SRK.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object.</p> <h3>pulPubKeyLength</h3>
<p>The <i>pulPubKeyLength</i> parameter is the length (in bytes) of the prgbPubKey parameter.</p> <h3>prgbPubKey</h3>
<p>The <i>prgbPubKey</i> parameter is the pointer to the memory block containing the public key blob retrieved for the key object referenced by hKey.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_OwnerGetSRKPubKey</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_TPM_UNSUPPORTED</small></dt> 
<dd>The TPM is not version 1.2 or later - (Note: still unimplemented)  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_OwnerGetSRKPubKey</b> conforms to the Trusted Computing Group Software Specification version 1.2</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_freememory/">Tspi_Context_FreeMemory</a></b>(3), <b><a href="/docs/linux/man/3-tspi_key_getpubkey/">Tspi_Key_GetPubKey</a></b>(3).</p>
