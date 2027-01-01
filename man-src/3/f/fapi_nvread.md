---
title: "Fapi_NvRead(3)"
name: "fapi_nvread"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_nvread/"
description: "Fapi_NvRead – Fapi_NvRead"
---

<p>Fapi_NvRead – Fapi_NvRead</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_NvRead (FAPI_CONTEXT *context, char const *path, uint8_t **data, size_t *size, char **logData)
TSS2_RC Fapi_NvRead_Async (FAPI_CONTEXT *context, char const *path)
TSS2_RC Fapi_NvRead_Finish (FAPI_CONTEXT *context, uint8_t **data, size_t *size, char **logData)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke NvRead either as one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_NvRead (<b>FAPI_CONTEXT</b> * context, char const * nvPath, uint8_t ** data, size_t * size, char ** logData)</h3>
<p>One-Call function for Fapi_NvRead</p>

<p>Reads data from an NV index within the TPM. The FAPI will automatically do the multiple reads if the NV index is larger than the TPM's TPM2_MAX_NV_BUFFER_SIZE.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>nvPath</i> The path of the NV index to read
<br/>
<i>data</i> The data that was read from the NV index
<br/>
<i>size</i> The size of data in bytes. May be NULL
<br/>
<i>logData</i> The log data of the NV index if the index is of type &quot;extend&quot;. May be NULL</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, nvPath or data is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if nvPath is not found.
<br/>
<i>TSS2_FAPI_RC_AUTHORIZATION_FAILED</i> if authorization fails.
<br/>
<i>TSS2_FAPI_RC_AUTHORIZATION_UNKNOWN</i> if don't know how to authenticate.
<br/>
<i>TSS2_FAPI_RC_NV_NOT_READABLE</i> if the NV is not a readable index.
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
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
<br/>
<i>TSS2_FAPI_RC_TRY_AGAIN</i> if an I/O operation is not finished yet and this function needs to be called again.
<br/>
<i>TSS2_FAPI_RC_GENERAL_FAILURE</i> if an internal error occurred.
<br/>
<i>TSS2_FAPI_RC_POLICY_UNKNOWN</i> if policy search for a certain policy digest was not successful.
<br/>
<i>TSS2_ESYS_RC_*</i> possible error codes of ESAPI.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.</p> <h3>TSS2_RC Fapi_NvRead_Async (<b>FAPI_CONTEXT</b> * context, char const * nvPath)</h3>
<p>Asynchronous function for Fapi_NvRead</p>

<p>Reads data from an NV index within the TPM. The FAPI will automatically do the multiple reads if the NV index is larger than the TPM's TPM2_MAX_NV_BUFFER_SIZE.</p>

<p>Call Fapi_NvRead_Finish to finish the execution of this command.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>nvPath</i> The path of the NV index to read</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context or nvPath is NULL. *
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if nvPath is not found.
<br/>
<i>TSS2_FAPI_RC_AUTHORIZATION_FAILED</i> if authorization fails.
<br/>
<i>TSS2_FAPI_RC_AUTHORIZATION_UNKNOWN</i> if don't know how to authenticate.
<br/>
<i>TSS2_FAPI_RC_NV_NOT_READABLE</i> if the NV is not a readable index.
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
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.</p> <h3>TSS2_RC Fapi_NvRead_Finish (<b>FAPI_CONTEXT</b> * context, uint8_t ** data, size_t * size, char ** logData)</h3>
<p>Asynchronous finish function for Fapi_NvRead</p>

<p>This function should be called after a previous Fapi_NvRead_Async.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>data</i> The data that was read from the NV index
<br/>
<i>size</i> The size of data in bytes. May be NULL
<br/>
<i>logData</i> The log data of the NV index if the index is of type &quot;extend&quot;. May be NULL</p>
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
<i>TSS2_FAPI_RC_BAD_PATH</i> if a path is used in inappropriate context or contains illegal characters.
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
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
