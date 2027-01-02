---
title: "TPMLIB_VolatileAll_Store(3)"
name: "tpmlib_volatileall_store"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_volatileall_store/"
description: "TPMLIB_VolatileAll_Store – store all volatile state of the TPM in a buffer"
---

<p>TPMLIB_VolatileAll_Store – store all volatile state of the TPM in a buffer</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_library.h&gt;
#include &lt;libtpms/tpm_error.h&gt;
TPM_RESULT TPMLIB_VolatileAll_Store(unsigned char **buffer,
uint32_t *buflen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPMLIB_VolatileAll_Store()</b> function is used to get the volatile state of the TPM. The function will allocate a <i>buffer</i> and return the number of bytes of state information in the <i>buflen</i> variable.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>TPM_SUCCESS</b></dt> 
<dd>The function completed successfully.</dd> 
<dt><b>TPM_FAIL</b></dt> 
<dd>General failure.</dd>
</dl>
<p>For a complete list of TPM error codes please consult the include file <b>libtpms/tpm_error.h</b></p> <h2>SEE ALSO</h2>
<p><b>TPMLIB_MainInit</b>(3), <b>TPMLIB_Terminate</b>(3), <b>TPMLIB_RegisterCallbacks</b>(3)</p>
