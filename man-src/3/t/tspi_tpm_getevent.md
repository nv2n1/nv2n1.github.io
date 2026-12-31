---
title: "tspi_tpm_getevent(3)"
name: "tspi_tpm_getevent"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_getevent/"
description: "Tspi_TPM_GetEvent- get a PCR event for a given PCR index and event number."
---

<p>Tspi_TPM_GetEvent- get a PCR event for a given PCR index and event number.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_GetEvent(TSS_HTPM hTPM,          UINT32         ulPcrIndex,
                             UINT32   ulEventNumber, TSS_PCR_EVENT* pPcrEvent);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_GetEvent</b> provides a PCR event for a given PCR index and event number.</p> <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>Handle of the TPM object.</p> <h3>ulPcrIndex</h3>
<p>Index of the PCR to request.</p> <h3>ulEventNumber</h3>
<p>Index of the event to request.</p> <h3>pPcrEvent</h3>
<p>Receives the PCR event data.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_GetEvent</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><b>hTPM</b> is not a valid handle to the TPM object.</dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An error occurred internal to the TSS.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_GetEvent</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_getevents/">Tspi_TPM_GetEvents</a></b>(3) <b><a href="/docs/linux/man/3-tspi_tpm_geteventlog/">Tspi_TPM_GetEventLog</a></b>(3).</p>
