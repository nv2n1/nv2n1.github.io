---
title: "TPM_IO_TpmEstablished_Reset(3)"
name: "tpm_io_tpmestablished_reset"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpm_io_tpmestablished_reset/"
description: "TPM_IO_TpmEstablished_Get – get the value of the TPMEstablished flag"
---

<p>TPM_IO_TpmEstablished_Get – get the value of the TPMEstablished flag</p>
<p>TPM_IO_TpmEstablished_Reset - reset the TPMEstablished flag</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_types.h&gt;
#include &lt;libtpms/tpm_tis.h&gt;
#include &lt;libtpms/tpm_error.h&gt;
TPM_RESULT TPM_IO_TpmEstablished_Get(TPM_BOOL *tpmEstablished);
TPM_RESULT TPM_IO_TpmEstablished_Reset(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPM_IO_TpmEstablished_Get()</b> function returns the value of the TPMEstablished flag of the TPM's permanent data.</p>
<p>The <b>TPM_IO_TpmEstablished_Reset()</b> function resets the TPMEstablished flag.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>TPM_SUCCESS</b></dt> 
<dd>The function completed successfully.</dd> 
<dt><b>TPM_FAIL</b></dt> 
<dd>General failure.</dd> 
<dt><b>TPM_BAD_LOCALITY</b></dt> 
<dd>The locality used for resetting the flags is wrong.</dd>
</dl>
<p>For a complete list of TPM error codes please consult the include file <b>libtpms/tpm_error.h</b></p> <h2>SEE ALSO</h2>
<p><b>TPMLIB_MainInit</b>(3), <b>TPMLIB_Terminate</b>(3), <b>TPMLIB_RegisterCallbacks</b>(3), <b>TPMLIB_Process</b>(3), <b>TPM_IO_Hash_Start</b>(3), <b>TPM_IO_Hash_End</b>(3), <b>TPM_IO_Hash_Data</b>(3)</p>
