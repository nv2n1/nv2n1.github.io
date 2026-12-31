---
title: "tspi_tpm_dirwrite(3)"
name: "tspi_tpm_dirwrite"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tspi_tpm_dirwrite/"
description: "Tspi_TPM_DirWrite – write to a Data Integrity Register"
---

<p><br/>
TCG Software Stack Developer's Reference
</p><h2>NAME</h2>
<p>Tspi_TPM_DirWrite - write to a Data Integrity Register</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tss/platform.h&gt;
#include &lt;tss/tcpa_defines.h&gt;
#include &lt;tss/tcpa_typedef.h&gt;
#include &lt;tss/tcpa_struct.h&gt;
#include &lt;tss/tss_typedef.h&gt;
#include &lt;tss/tss_structs.h&gt;
#include &lt;tss/tspi.h&gt;
TSS_RESULT Tspi_TPM_DirWrite(TSS_HTPM hTPM,            UINT32 ulDirIndex,
                             UINT32   ulDirDataLength, BYTE*  rgbDirData);</code></pre><h2>DESCRIPTION</h2>
<p><b>Tspi_TPM_DirWrite</b> writes a data integrity register. You need to know the DIR index and data you wish to write to the DIR prior to using this command.</p>
 <h2>PARAMETERS</h2> <h3>hTPM</h3>
<p>The <i>hTPM</i> parameter is used to specify the handle of the TPM object.</p> <h3>ulDirIndex</h3>
<p>The <i>ulDirIndex</i> parameter is the index of the DIR to write. To query the TPM for the number of DIR registers it supports, use <b><a href="/docs/linux/man/3-tspi_tpm_getcapability/">Tspi_TPM_GetCapability</a></b>(3).</p> <h3>ulDirDataLength</h3>
<p>The <i>ulDirDataLength</i> parameter is the length in bytes of the <i>rgbDirData</i> parameter.</p> <h3>rgbDirData</h3>
<p>The <i>rgbDirData</i> parameter is a pointer to memory containing the data to be written to the DIR.</p>
 <h2>RETURN CODES</h2>
<p><b>Tspi_TPM_DirWrite</b> returns TSS_SUCCESS on success, otherwise one of the following values is returned:</p>
<dl> 
<dt><small>TSS_E_INVALID_HANDLE</small></dt> 
<dd><i>hTPM</i> is not a valid handle.  </dd> 
<dt><small>TSS_E_INTERNAL_ERROR</small></dt> 
<dd>An internal SW error has been detected.  </dd> 
<dt><small>TSS_E_BAD_PARAMETER</small></dt> 
<dd>One or more parameters is bad.  </dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>Tspi_TPM_DirWrite</b> conforms to the Trusted Computing Group Software Specification version 1.1 Golden</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-tspi_tpm_getcapability/">Tspi_TPM_GetCapability</a></b>(3), <b><a href="/docs/linux/man/3-tspi_tpm_dirread/">Tspi_TPM_DirRead</a></b>(3).</p>
