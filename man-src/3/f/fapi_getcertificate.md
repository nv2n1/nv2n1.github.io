---
title: "Fapi_GetCertificate(3)"
name: "fapi_getcertificate"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_getcertificate/"
description: "Fapi_GetCertificate – Fapi_GetCertificate"
---

<p>Fapi_GetCertificate – Fapi_GetCertificate</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_GetCertificate (FAPI_CONTEXT *context, char const *path, char **x509certData)
TSS2_RC Fapi_GetCertificate_Async (FAPI_CONTEXT *context, char const *path)
TSS2_RC Fapi_GetCertificate_Finish (FAPI_CONTEXT *context, char **x509certData)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke GetCertificate either as one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_GetCertificate (<b>FAPI_CONTEXT</b> * context, char const * path, char ** x509certData)</h3>
<p>One-Call function for Fapi_GetCertificate</p>

<p>Gets an x.509 certificate for the key at a given path.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>path</i> The path to the key whose certificate is created
<br/>
<i>x509certData</i> The PEM-encoded certificate</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, path or x509CertData is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if path does not map to a FAPI entity.
<br/>
<i>TSS2_FAPI_RC_BAD_KEY</i> if the key is unsuitable for the requested operation.
<br/>
<i>TSS2_FAPI_RC_NO_CERTIFICATE</i> if there is not a x.509 cert associated with the path of the key.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if a key was not found.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
<br/>
<i>TSS2_FAPI_RC_TRY_AGAIN</i> if an I/O operation is not finished yet and this function needs to be called again.
<br/>
<i>TSS2_FAPI_RC_GENERAL_FAILURE</i> if an internal error occurred.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if the path is used in inappropriate context or contains illegal characters.</p> <h3>TSS2_RC Fapi_GetCertificate_Async (<b>FAPI_CONTEXT</b> * context, char const * path)</h3>
<p>Asynchronous function for Fapi_GetCertificate</p>

<p>Gets an x.509 certificate for the key at a given path.</p>

<p>Call Fapi_GetCertificate_Finish to finish the execution of this command.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>path</i> The path to the key whose certificate is created</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context or path is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if path does not map to a FAPI entity.
<br/>
<i>TSS2_FAPI_RC_BAD_KEY</i> if the key is unsuitable for the requested operation.
<br/>
<i>TSS2_FAPI_RC_NO_CERTIFICATE</i> if there is not a x.509 cert associated with the path of the key.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if a key was not found.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if the path is used in inappropriate context or contains illegal characters.</p> <h3>TSS2_RC Fapi_GetCertificate_Finish (<b>FAPI_CONTEXT</b> * context, char ** x509certData)</h3>
<p>Asynchronous finish function for Fapi_GetCertificate</p>

<p>This function should be called after a previous Fapi_GetCertificate_Async.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>x509certData</i> The PEM-encoded certificate</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context or x509certData is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_TRY_AGAIN</i> if the asynchronous operation is not yet complete. Call this function again later.
<br/>
<i>TSS2_FAPI_RC_GENERAL_FAILURE</i> if an internal error occurred.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
