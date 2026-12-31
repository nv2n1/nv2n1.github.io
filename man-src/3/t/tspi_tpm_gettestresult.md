---
title: "tspi_tpm_gettestresult(3)"
name: "tspi_tpm_gettestresult"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_gettestresult/"
description: "Tspi_TPM_GetTestResult- get manufacturer specific information regarding the results of a self test."
---

<p>Tspi_TPM_GetTestResult- get manufacturer specific information regarding the results of a self test.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_GetTestResult(TSS_HTPM hTPM, UINT32* pulTestResultLength, BYTE** prgbTestResult);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_GetTestResult</b> is provided by a manufacturer of a TPM to provide manufacturer specific self test results.</p> <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>Handle of the TPM object</p> <h3>pulTestREsultLength</h3>
<p>Receives the length (in bytes) of the prgbTestResult parameter</p> <h3>prgbTestResult</h3>
<p>Pointer to the memory block containing the TPM manufacturer specific information.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_GetTestResult</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><b>hTPM</b> is not a valid handle to the TPM object.</dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An error occurred internal to the TSS.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_GetTestResult</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_selftestfull/">Tspi_TPM_SelfTestFull</a></b>(3).</p>
