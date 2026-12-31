---
title: "tspi_tpm_selftestfull(3)"
name: "tspi_tpm_selftestfull"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_selftestfull/"
description: "Tspi_TPM_SelfTestFull – perform a self-test of each internal TPM function"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_SelfTestFull - perform a self-test of each internal TPM function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_SelfTestFull(TSS_HTPM hTPM);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_SelfTestFull</b> assures that the TPM is functioning as designed. For FIPS certification, crypto modules are required to test themselves before they are used, and this command is used to fulfill that requirement. This command can also be used to check the TPM whenever such a check is desired. <b>This command is not</b> <b>currently implemented</b>.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object on which the self-tests will be run.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_GetStatus</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_SelfTestFull</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_certifyselftest/">Tspi_TPM_CertifySelfTest</a></b>(3), <b>Tspi_TPM_GetTestResults</b>(3).</p>
