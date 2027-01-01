---
title: "Fapi_GetRandom(3)"
name: "fapi_getrandom"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_getrandom/"
description: "Fapi_GetRandom – Fapi_GetRandom"
---

<p>Fapi_GetRandom – Fapi_GetRandom</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_GetRandom (FAPI_CONTEXT *context, size_t numBytes, uint8_t **data)
TSS2_RC Fapi_GetRandom_Async (FAPI_CONTEXT *context, size_t numBytes)
TSS2_RC Fapi_GetRandom_Finish (FAPI_CONTEXT *context, uint8_t **data)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke GetRandom either as one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_GetRandom (<b>FAPI_CONTEXT</b> * context, size_t numBytes, uint8_t ** data)</h3>
<p>One-Call function for Fapi_GetRandom</p>

<p>Creates an array with a specified number of bytes. May execute the underlying TPM command multiple times if the requested number of bytes is too big.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>numBytes</i> The number of bytes requested from the TPM
<br/>
<i>data</i> The array of random bytes returned from the TPM</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context or data is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if numBytes is 0.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_NO_TPM</i> if FAPI was initialized in no-TPM-mode via its config file.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if a key was not found.
<br/>
<i>TSS2_FAPI_RC_TRY_AGAIN</i> if an I/O operation is not finished yet and this function needs to be called again.
<br/>
<i>TSS2_FAPI_RC_GENERAL_FAILURE</i> if an internal error occurred.
<br/>
<i>TSS2_FAPI_RC_AUTHORIZATION_UNKNOWN</i> if a required authorization callback is not set.
<br/>
<i>TSS2_FAPI_RC_AUTHORIZATION_FAILED</i> if the authorization attempt fails.
<br/>
<i>TSS2_FAPI_RC_POLICY_UNKNOWN</i> if policy search for a certain policy digest was not successful.
<br/>
<i>TSS2_ESYS_RC_*</i> possible error codes of ESAPI.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if the path is used in inappropriate context or contains illegal characters.</p> <h3>TSS2_RC Fapi_GetRandom_Async (<b>FAPI_CONTEXT</b> * context, size_t numBytes)</h3>
<p>Asynchronous function for Fapi_GetRandom</p>

<p>Creates an array with a specified number of bytes. May execute the underlying TPM command multiple times if the requested number of bytes is too big.</p>

<p>Call Fapi_GetRandom_Finish to finish the execution of this command.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>numBytes</i> The number of bytes requested from the TPM</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if numBytes is 0.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_NO_TPM</i> if FAPI was initialized in no-TPM-mode via its config file.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if a key was not found.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if the path is used in inappropriate context or contains illegal characters.</p> <h3>TSS2_RC Fapi_GetRandom_Finish (<b>FAPI_CONTEXT</b> * context, uint8_t ** data)</h3>
<p>Asynchronous finish function for Fapi_GetRandom</p>

<p>This function should be called after a previous Fapi_GetRandom_Async.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>data</i> The array of random bytes returned from the TPM</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context or data is NULL.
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
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if a key was not found.
<br/>
<i>TSS2_FAPI_RC_AUTHORIZATION_UNKNOWN</i> if a required authorization callback is not set.
<br/>
<i>TSS2_FAPI_RC_AUTHORIZATION_FAILED</i> if the authorization attempt fails.
<br/>
<i>TSS2_FAPI_RC_POLICY_UNKNOWN</i> if policy search for a certain policy digest was not successful.
<br/>
<i>TSS2_ESYS_RC_*</i> possible error codes of ESAPI.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if the path is used in inappropriate context or contains illegal characters.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
