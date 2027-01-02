---
title: "TPMLIB_DecodeBlob(3)"
name: "tpmlib_decodeblob"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_decodeblob/"
description: "TPMLIB_DecodeBlob – Decode a base64-encode TPM blob"
---

<p>TPMLIB_DecodeBlob – Decode a base64-encode TPM blob</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_types.h&gt;
#include &lt;libtpms/tpm_library.h&gt;
TPM_RESULT TPMLIB_DecodeBlob(const char *buffer,
enum TPMLIB_BlobType type,
unsigned char **result
size_t *result_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPMLIB_DecodeBlob()</b> function is used to decode a base64-encoded TPM state blob. The caller must pass what type of blob is expected to be decoded and following that the function will look for the start and end markers of the data.</p>
<p>The following types of blobs are supported along with their start and end markers:</p>
<dl> 
<dt><b>BLOB_TYPE_INITSTATE</b></dt> 
<dd>'-----BEGIN INITSTATE-----' marks the beginning of the base64-encoded blob. <p>'-----END INITSTATE-----' marks the end of the base64-encoded blob.</p> </dd>
</dl>
<p>This function is useful when passing state to the TPM inside the callback that is invoked to get the TPM's state blob. See <i>TPMLIB_RegisterCallbacks</i>(3).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>TPM_SUCCESS</b></dt> 
<dd>The function completed successfully.</dd> 
<dt><b>TPM_SIZE</b></dt> 
<dd>The size of a requested buffer exceeds the limit or the system is out of memory.</dd> 
<dt><b>TPM_FAIL</b></dt> 
<dd>An error occurred while attempting to decode the blob.</dd>
</dl>
<p>For a complete list of TPM error codes please consult the include file <b>libtpms/tpm_error.h</b></p> <h2>SEE ALSO</h2>
<p><b>TPMLIB_MainInit</b>(3), <b>TPMLIB_RegisterCallbacks</b>(3)</p>
