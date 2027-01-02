---
title: "TPM_Realloc(3)"
name: "tpm_realloc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpm_realloc/"
description: "TPM_Malloc – Allocate memory"
---

<p>TPM_Malloc – Allocate memory</p>
<p>TPM_Realloc - Reallocate memory</p>
<p>TPM_Free - Free memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_types.h&gt;
#include &lt;libtpms/tpm_memory.h&gt;
#include &lt;libtpms/tpm_error.h&gt;
TPM_RESULT TPM_Malloc(unsigned char **buffer,
uint32_t size);
TPM_RESULT TPM_Realloc(unsigned char **buffer,
uint32_t size);
void TPM_Free(unsigned char *buffer);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPM_Malloc()</b> function is used to allocate a buffer of the given size. The allocated buffer will be returned in the <i>buffer</i> parameter.</p>
<p>The <b>TPM_Realloc()</b> function is used to resize a buffer. The new size of the buffer is given in the <i>size</i> parameter. The reallocated buffer will contain the data from the original buffer.</p>
<p>Both functions have the restriction that the buffer they can allocate is limited to <b>TPM_ALLOC_MAX</b> (64k) bytes. This size is sufficient for all buffers needed by the TPM.</p>
<p>Upon successful completion, the functions return <b>TPM_SUCCESS</b>. In case the requested buffer exceeds the limit, <b>TPM_SIZE</b> will be returned. See further possible error codes below.</p>
<p>The <b>TPM_Free()</b> function frees the memory previously allocated using either <b>TPM_Malloc()</b> or <b>TPM_Realloc()</b>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>TPM_SUCCESS</b></dt> 
<dd>The function completed successfully.</dd> 
<dt><b>TPM_SIZE</b></dt> 
<dd>The size of the requested buffer exceeds the limit or the system is out of memory.</dd> 
<dt><b>TPM_FAIL</b></dt> 
<dd>Requested buffer is of size 0.</dd>
</dl>
<p>For a complete list of TPM error codes please consult the include file <b>libtpms/tpm_error.h</b></p> <h2>SEE ALSO</h2>
<p><b>TPMLIB_MainInit</b>(3), <b>TPMLIB_Terminate</b>(3) <b>TPMLIB_Process</b>(3), <b>TPMLIB_RegisterCallbacks</b>(3), <b>TPMLIB_GetVersion</b>(3)</p>
