---
title: "tspi_tpm_setstatus(3)"
name: "tspi_tpm_setstatus"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_setstatus/"
description: "Tspi_TPM_SetStatus – modify the TPM's status"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_SetStatus - modify the TPM's status</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_SetStatus(TSS_HTPM hTPM, TSS_FLAG statusFlag,
                              TSS_BOOL fTpmState);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_SetStatus</b> alters the status of the TPM. Depending on the chosen <i>statusFlag</i>, <i>fTpmState</i> may or may not be ignored. This command requires that the TPM be on and the handle to the TPM available. <b>This command is not currently</b> <b>implemented</b>.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object.</p> <h3>statusFlag</h3>
<p>The <i>statusFlag</i> parameter is what the TPM status should be set to.</p> <h3>fTpmState</h3>
<p>The <i>fTpmState</i> parameter is the status value to set. For some states, this flag is ignored.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_SetStatus</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_SetStatus</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_getstatus/">Tspi_TPM_GetStatus</a></b>(3), <b><a href="/docs/linux/man/3-tspi_tpm_getcapability/">Tspi_TPM_GetCapability</a></b>(3).</p>
