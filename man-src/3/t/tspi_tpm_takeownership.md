---
title: "tspi_tpm_takeownership(3)"
name: "tspi_tpm_takeownership"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_takeownership/"
description: "Tspi_TPM_TakeOwnership – take ownership of a TPM"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_TakeOwnership - take ownership of a TPM</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_TakeOwnership(TSS_HTPM hTPM, TSS_HKEY hKeySRK,
                                  TSS_HKEY hEndorsementPubKey);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_TakeOwnership</b> takes ownership of a TPM. Taking ownership is the process of inserting a shared secret into the TPM. The owner of the TPM (anyone who knows the shared secret) has the right to perform special operations.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object.</p> <h3>hKeySRK</h3>
<p>The <i>hKeySRK</i> parameter is the handle to the object representing the TPM's Storage Root Key.</p> <h3>hEndorsementPubKey</h3>
<p>The <i>hEndorsementPubKey</i> parameter is the handle to the object representing the TPM's endorsement public key. This key is required for encrypting the secret of the SRK and the TPM owner secret. If NULL, the TSP internally queries the TPM for that endorsement public key.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_TakeOwnership</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd>Either the TPM or one of the key handles is not valid.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_TakeOwnership</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_clearowner/">Tspi_TPM_ClearOwner</a></b>(3)</p>
