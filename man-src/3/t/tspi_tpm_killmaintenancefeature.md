---
title: "tspi_tpm_killmaintenancefeature(3)"
name: "tspi_tpm_killmaintenancefeature"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_killmaintenancefeature/"
description: "Tspi_TPM_KillMaintenanceFeature – Disables the ability to create a maintenance archive"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_KillMaintenanceFeature - Disables the ability to create a maintenance archive</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_KillMaintenanceFeature(TSS_HTPM hTPM);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_KillMaintenanceFeature</b> disables the functionality of creating a maintenance archive. <b>This feature is</b> <b>not yet implemented</b>.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_KillMaintenanceFeature</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_NOTIMPL</small></dt> 
<dd>The function is not implemented.   </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_KillMaintenanceFeature</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_createmaintenancearchive/">Tspi_TPM_CreateMaintenanceArchive</a></b>(3), <b><a href="/docs/linux/man/3-tspi_tpm_loadmaintenancepubkey/">Tspi_TPM_LoadMaintenancePubKey</a></b>(3), <b><a href="/docs/linux/man/3-tspi_tpm_checkmaintenancepubkey/">Tspi_TPM_CheckMaintenancePubKey</a></b>(3).</p>
