---
title: "tspi_tpm_dirread(3)"
name: "tspi_tpm_dirread"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_dirread/"
description: "Tspi_TPM_DirRead – Read a Data Integrity Register"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_DirRead - Read a Data Integrity Register</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_DirRead(TSS_HTPM hTPM,             UINT32 ulDirIndex,
                            UINT32*  pulDirDataLength, BYTE** prgbDirData);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_DirRead</b> reads a data integrity register. DIRs are non-volatile (persistent across reboots) memory areas maintained by the TPM.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object.</p> <h3>ulDirIndex</h3>
<p>The <i>ulDirIndex</i> parameter is the index of the DIR to read. To query the TPM for the number of DIR registers it supports, use <b><a href="/docs/linux/man/3-tspi_tpm_getcapability/">Tspi_TPM_GetCapability</a></b>(3).</p> <h3>pulDirDataLength</h3>
<p>The <i>pulDirDataLength</i> parameter receives the length in bytes of the <i>prgbDirData</i> parameter.</p> <h3>prgbDirData</h3>
<p>The <i>prgbDirData</i> parameter receives a pointer to memory containing the DIR data.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_DirRead</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_DirRead</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_getcapability/">Tspi_TPM_GetCapability</a></b>(3), <b><a href="/docs/linux/man/3-tspi_tpm_dirwrite/">Tspi_TPM_DirWrite</a></b>(3).</p>
