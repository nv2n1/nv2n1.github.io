---
title: "tspi_tpm_getrandom(3)"
name: "tspi_tpm_getrandom"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_getrandom/"
description: "Tspi_TPM_GetRandom – generate a random number on the TPM"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_GetRandom - generate a random number on the TPM</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_GetRandom(TSS_HTPM hTPM, UINT32 size, BYTE** random);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_GetRandom</b> gets a good random number for the purpose of generating symmetric keys, nonces, or seeding a random number generator.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object. The command to get the TPM to test itself will be sent here.</p> <h3>size</h3>
<p>The <i>size</i> parameter is the number of random bytes requested.</p> <h3>random</h3>
<p>The <i>random</i> parameter is a pointer to memory containing the random data. This is where the generated number goes. Because this internally allocates memory, Tspi_Context_FreeMemory should also be used.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_GetRandom</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_GetRandom</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_context_freememory/">Tspi_Context_FreeMemory</a></b>(3).</p>
