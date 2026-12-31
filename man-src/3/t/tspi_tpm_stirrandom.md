---
title: "tspi_tpm_stirrandom(3)"
name: "tspi_tpm_stirrandom"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_stirrandom/"
description: "Tspi_TPM_StirRandom – add entropy to the TPM random number generator"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_StirRandom - add entropy to the TPM random number generator</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_StirRandom(TSS_HTPM hTPM, UINT32 ulEntropyDataLength, BYTE* rgbEntropyData);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_StirRandom</b> adds entropy to the TPM random number generator for the purpose of generating better random numbers. The <i>entropy</i> variable should assigned an appropriately seeded random number before this function is called.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object. The command to get the TPM to test itself will be sent here.</p> <h3>ulEntropyDataLength</h3>
<p>The <i>ulEntropyDataLength</i> parameter is the length in bytes of the <i>rgbEntropyData</i> parameter.</p> <h3>rgbEntropyData</h3>
<p>The <i>rgbEntropyData</i> parameter is a pointer to the entropy data.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_StirRandom</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_StirRandom</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_getrandom/">Tspi_TPM_GetRandom</a></b>(3).</p>
