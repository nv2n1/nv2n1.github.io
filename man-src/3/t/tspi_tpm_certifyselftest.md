---
title: "tspi_tpm_certifyselftest(3)"
name: "tspi_tpm_certifyselftest"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_certifyselftest/"
description: "Tspi_TPM_CertifySelfTest- have the TPM sign its self test data"
---

<p>Tspi_TPM_CertifySelfTest- have the TPM sign its self test data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_CertifySelfTest(TSS_HTPM        hTPM, TSS_HKEY hKey,
                                    TSS_VALIDATION* pValidationData );</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_CertifySelfTest</b> performs a self-test of each internal TPM function and returns an authenticated value (signature) if the test has passed.</p> <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>Handle of the TPM object</p> <h3>hKey</h3>
<p>Handle of the signature key object</p> <h3>pValidationData</h3>
<p>Validation data structure. [IN] Provide externalData information required to compute the signature. [OUT] On successful completion of the ocmmand, the structure provides a buffer containing the validation data and a buffer containing the data the validation data was computed from.</p> <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_CertifySelfTest</b> returns TSS_SUCCESS on success, otherwise one of the following values are returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><b>hTPM</b> is not a valid handle to a TPM object.</dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An error occurred internal to the TSS.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_CertifySelfTest</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_selftestfull/">Tspi_TPM_SelfTestFull</a></b>(3).</p>
