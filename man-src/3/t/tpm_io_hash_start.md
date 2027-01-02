---
title: "TPM_IO_Hash_Start(3)"
name: "tpm_io_hash_start"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpm_io_hash_start/"
description: "TPM_IO_Hash_Start – indicate the beginging of a TPM TIS hash operation"
---

<p>TPM_IO_Hash_Start – indicate the beginging of a TPM TIS hash operation</p>
<p>TPM_IO_Hash_Data - hash the provided data</p>
<p>TPM_IO_Hash_End - indicate the end of a TPM TIS hash operation</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_types.h&gt;
#include &lt;libtpms/tpm_tis.h&gt;
#include &lt;libtpms/tpm_error.h&gt;
TPM_RESULT TPM_IO_Hash_Start(void);
TPM_RESULT TPM_IO_Hash_Data(const unsigned char *data,
uint32_t data_length);
TPM_RESULT TPM_IO_Hash_End(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPM_IO_Hash_Start()</b> function can be used by an implementation of the TPM TIS hardware interface to indicate the beginning of a hash operation. Following the TPM TIS interface specification it resets several PCRs and terminates existing transport sessions. The <b>TPM_IO_Hash_Data()</b> function is used to send the data to be hashed to the TPM. The <b>TPM_IO_Hash_End()</b> function calculates the final hash and stores it in the locality 4 PCR. The 3 functions must be called in the order they were explained.</p>
<p>The implementation of the above functions handles all TPM-internal actions such as the setting and clearing of permanent flags and PCRs and the calculation of the hash. Any functionality related to the TPM's TIS interface and the handling of flags, locality and state has to be implemented by the caller.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>TPM_SUCCESS</b></dt> 
<dd>The function completed successfully.</dd> 
<dt><b>TPM_FAIL</b></dt> 
<dd>General failure.</dd> 
<dt><b>TPM_INVALID_POSTINIT</b></dt> 
<dd>The <b>TPM_IO_Hash_Start()</b> function was called before the TPM received a TPM_Startup command.</dd> 
<dt><b>TPM_SHA_THREAD</b></dt> 
<dd>The <b>TPM_IO_Hash_Data()</b> or <b>TPM_IO_Hash_End()</b> functions were called before the <b>TPM_IO_Hash_Start()</b> function.</dd>
</dl>
<p>For a complete list of TPM error codes please consult the include file <b>libtpms/tpm_error.h</b></p> <h2>SEE ALSO</h2>
<p><b>TPMLIB_MainInit</b>(3), <b>TPMLIB_Terminate</b>(3), <b>TPMLIB_RegisterCallbacks</b>(3), <b>TPMLIB_Process</b>(3)</p>
