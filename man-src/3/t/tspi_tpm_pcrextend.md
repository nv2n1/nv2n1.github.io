---
title: "tspi_tpm_pcrextend(3)"
name: "tspi_tpm_pcrextend"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_pcrextend/"
description: "Tspi_TPM_PcrExtend – extend a PCR register and optionally write the PCR event log."
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_PcrExtend - extend a PCR register and optionally write the PCR event log.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_PcrExtend(TSS_HTPM       hTPM,              UINT32 ulPcrIndex,
                              UINT32         ulPcrDataLength,   BYTE*  pbPcrData,
                              TSS_PCR_EVENT* pPcrEvent,
                              UINT32*        pulPcrValueLength, BYTE** prgbPcrValue);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_PcrExtend</b> extends a PCR register and writes the PCR event log if one is supplied by the user.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object. The command to get the TPM to test itself will be sent here.</p> <h3>ulPcrIndex</h3>
<p>The <i>ulPcrIndex</i> parameter is the index of the PCR to extend.</p> <h3>ulPcrDataLength</h3>
<p>The <i>ulPcrDataLength</i> parameter is the length in bytes of the <i>pbPcrData</i> parameter.</p> <h3>pbPcrData</h3>
<p>The <i>pbPcrData</i> parameter is a pointer to data which will be used in the extend operation.</p> <h3>pPcrEvent</h3>
<p>The <i>pPcrEvent</i> parameter is the TSS_PCR_EVENT structure to be passed to the TCS to record the extend event. If <i>pPcrEvent</i> is not NULL, the application should fill out the members of the structure that it cares about.</p> <h3>pulPcrValueLength</h3>
<p>The <i>pulPcrValueLength</i> parameter receives the length in bytes of the <i>prgbPcrValue</i> parameter.</p> <h3>prgbPcrValue</h3>
<p>The <i>prgbPcrValue</i> receives a pointer to the memory block containing the PCR data after the extend operation.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_PcrExtend</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_PcrExtend</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_pcrread/">Tspi_TPM_PcrRead</a></b>(3).</p>
