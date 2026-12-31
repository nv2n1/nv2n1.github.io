---
title: "tspi_tpm_geteventlog(3)"
name: "tspi_tpm_geteventlog"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_geteventlog/"
description: "Tspi_TPM_GetEventLog- get the entire PCR event log."
---

<p>Tspi_TPM_GetEventLog- get the entire PCR event log.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_GetEventLog(TSS_HTPM        hTPM, UINT32* pulEventNumber,
                                TSS_PCR_EVENT** prgPcrEvents);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_GetEventLog</b> provides the whole event log that was used to create all of the PCRs.</p> <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>Handle of the TPM object.</p> <h3>pulEventNumber</h3>
<p>Receives number of returned event data structures in prgPcrEvents parameter.</p> <h3>prgPcrEvents</h3>
<p>Receives a pointer to an array of PCR event data. If NULL, only the numberof elements is returned in pulEventNumber parameter.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_GetEventLog</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><b>hTPM</b> is not a valid handle to the TPM object.</dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An error occurred internal to the TSS.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_GetEventLog</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_getevent/">Tspi_TPM_GetEvent</a></b>(3) <b><a href="/docs/linux/man/3-tspi_tpm_getevents/">Tspi_TPM_GetEvents</a></b>(3).</p>
