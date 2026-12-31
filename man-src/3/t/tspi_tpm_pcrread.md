---
title: "tspi_tpm_pcrread(3)"
name: "tspi_tpm_pcrread"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_pcrread/"
description: "Tspi_TPM_PcrRead – read the value in a PCR register"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_PcrRead - read the value in a PCR register</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_PcrRead(TSS_HTPM hTPM,              UINT32 ulPcrIndex,
                            UINT32*  pulPcrValueLength, BYTE** prgbPcrValue);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_PcrRead</b> reads a PCR register to find the current values.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object. The command to get the TPM to test itself will be sent here.</p> <h3>ulPcrIndex</h3>
<p>The <i>ulPcrIndex</i> parameter is the index of the PCR to read.</p> <h3>pulPcrValueLength</h3>
<p>The <i>pulPcrValueLength</i> parameter receives the length in bytes of the <i>prgbPcrValue</i> parameter.</p> <h3>prgbPcrValue</h3>
<p>The <i>prgbPcrValue</i> parameter receives a pointer to the memory block containing the PCR data.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_PcrRead</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_PcrRead</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_pcrextend/">Tspi_TPM_PcrExtend</a></b>(3).</p>
