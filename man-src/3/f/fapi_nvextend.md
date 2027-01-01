---
title: "Fapi_NvExtend(3)"
name: "fapi_nvextend"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_nvextend/"
description: "Fapi_NvExtend – Fapi_NvExtend"
---

<p>Fapi_NvExtend – Fapi_NvExtend</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_NvExtend (FAPI_CONTEXT *context, char const *path, uint8_t const *data, size_t size, char const *logData)
TSS2_RC Fapi_NvExtend_Async (FAPI_CONTEXT *context, char const *path, uint8_t const *data, size_t size, char const *logData)
TSS2_RC Fapi_NvExtend_Finish (FAPI_CONTEXT *context)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke NvExtend either as one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_NvExtend (<b>FAPI_CONTEXT</b> * context, char const * nvPath, uint8_t const * data, size_t dataSize, char const * logData)</h3>
<p>One-Call function for Fapi_NvExtend</p>

<p>Performs an extend operation on an NV index with the type extend.</p>

<p><b>Parameters</b></p>
<p><i>context</i> the FAPI context
<br/>
<i>nvPath</i> The path to the NV index that is extended
<br/>
<i>data</i> The data to extend on the NV index
<br/>
<i>dataSize</i> The size of the data to extend. Must be smaller than 1024
<br/>
<i>logData</i> A JSON representation of the data that is written to the event log. May be NULL</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, nvPath, or data is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if nvPath is not found.
<br/>
<i>TSS2_FAPI_RC_NV_WRONG_TYPE</i> if the NV is not an extendable index.
<br/>
<i>TSS2_FAPI_RC_POLICY_UNKNOWN</i> if the policy is unknown.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_NO_TPM</i> if FAPI was initialized in no-TPM-mode via its config file.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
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
<i>TSS2_ESYS_RC_*</i> possible error codes of ESAPI.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.</p> <h3>TSS2_RC Fapi_NvExtend_Async (<b>FAPI_CONTEXT</b> * context, char const * nvPath, uint8_t const * data, size_t dataSize, char const * logData)</h3>
<p>Asynchronous function for Fapi_NvExtend</p>

<p>Performs an extend operation on an NV index with the type extend.</p>

<p>Call Fapi_NvExtend_Finish to finish the execution of this command.</p>

<p><b>Parameters</b></p>
<p><i>context</i> the FAPI context
<br/>
<i>nvPath</i> The path to the NV index that is extended
<br/>
<i>data</i> The data to extend on the NV index
<br/>
<i>dataSize</i> The size of the data to extend. Must be smaller than 1024
<br/>
<i>logData</i> A JSON representation of the data that is written to the event log. May be NULL</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, nvPath, or data is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if dataSize is larger than 1024
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if nvPath is not found.
<br/>
<i>TSS2_FAPI_RC_NV_WRONG_TYPE</i> if the NV is not an extendable index.
<br/>
<i>TSS2_FAPI_RC_POLICY_UNKNOWN</i> if the policy is unknown.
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
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.</p> <h3>TSS2_RC Fapi_NvExtend_Finish (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Asynchronous finish function for Fapi_NvExtend</p>

<p>This function should be called after a previous Fapi_NvExtend.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b></p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context is NULL.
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
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
<br/>
<i>TSS2_FAPI_RC_GENERAL_FAILURE</i> if an internal error occurred.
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
