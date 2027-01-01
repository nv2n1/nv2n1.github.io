---
title: "Fapi_CreateSeal(3)"
name: "fapi_createseal"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_createseal/"
description: "Fapi_CreateSeal – Fapi_CreateSeal"
---

<p>Fapi_CreateSeal – Fapi_CreateSeal</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_CreateSeal (FAPI_CONTEXT *context, char const *path, char const *type, size_t size, char const *policyPath, char const *authValue, uint8_t const *data)
TSS2_RC Fapi_CreateSeal_Async (FAPI_CONTEXT *context, char const *path, char const *type, size_t size, char const *policyPath, char const *authValue, uint8_t const *data)
TSS2_RC Fapi_CreateSeal_Finish (FAPI_CONTEXT *context)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke CreateSeal either as one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_CreateSeal (<b>FAPI_CONTEXT</b> * context, char const * path, char const * type, size_t size, char const * policyPath, char const * authValue, uint8_t const * data)</h3>
<p>One-Call function for Fapi_CreateSeal</p>

<p>Creates a sealed object and stores it in the FAPI metadata store. If no data is provided, the TPM generates random data to fill the sealed object.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>path</i> The path to the new sealed object
<br/>
<i>type</i> The type of the new sealed object. May be NULL
<br/>
<i>size</i> The size of the new sealed object. Must not be 0
<br/>
<i>policyPath</i> The path to the policy that is associated with the new sealed object. May be NULL
<br/>
<i>authValue</i> The authorization value for the new sealed object. May be NULL
<br/>
<i>data</i> The data that is to be sealed within the new object. May be NULL</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, or path is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if the parent key does not map to a FAPI key.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if policyPath is non-NULL and does not map to a FAPI key.
<br/>
<i>TSS2_FAPI_RC_PATH_ALREADY_EXISTS</i> if a sealed object already exists at path.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if the keyType is invalid.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_NO_TPM</i> if FAPI was initialized in no-TPM-mode via its config file.
<br/>
<i>TSS2_FAPI_RC_TRY_AGAIN</i> if an I/O operation is not finished yet and this function needs to be called again.
<br/>
<i>TSS2_FAPI_RC_AUTHORIZATION_UNKNOWN</i> if a required authorization callback is not set.
<br/>
<i>TSS2_ESYS_RC_*</i> possible error codes of ESAPI.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.
<br/>
<i>TSS2_FAPI_RC_GENERAL_FAILURE</i> if an internal error occured.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.
<br/>
<i>TSS2_FAPI_RC_AUTHORIZATION_FAILED</i> if the authorization attempt fails.
<br/>
<i>TSS2_FAPI_RC_POLICY_UNKNOWN</i> if policy search for a certain policy digest was not successful.</p> <h3>TSS2_RC Fapi_CreateSeal_Async (<b>FAPI_CONTEXT</b> * context, char const * path, char const * type, size_t size, char const * policyPath, char const * authValue, uint8_t const * data)</h3>
<p>Asynchronous function for Fapi_CreateSeal</p>

<p>Creates a sealed object and stores it in the FAPI metadata store. If no data is provided, the TPM generates random data to fill the sealed object.</p>

<p>Call Fapi_CreateSeal_Finish to finish the execution of this command.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>path</i> The path to the new sealed object
<br/>
<i>type</i> The type of the new sealed object. May be NULL
<br/>
<i>size</i> The size of the new sealed object. Must not be 0
<br/>
<i>policyPath</i> The path to the policy that is associated with the new sealed object. May be NULL
<br/>
<i>authValue</i> The authorization value for the new sealed object. May be NULL
<br/>
<i>data</i> The data that is to be sealed within the new object. May be NULL</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, or path is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if the parent key does not map to a FAPI key.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if policyPath is non-NULL and does not map to a FAPI key.
<br/>
<i>TSS2_FAPI_RC_PATH_ALREADY_EXISTS</i> if a sealed object already exists at path.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if the keyType is invalid.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_NO_TPM</i> if FAPI was initialized in no-TPM-mode via its config file.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.</p> <h3>TSS2_RC Fapi_CreateSeal_Finish (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Asynchronous finish function for Fapi_CreateSeal</p>

<p>This function should be called after a previous Fapi_CreateSeal.</p>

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
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
<br/>
<i>TSS2_FAPI_RC_AUTHORIZATION_UNKNOWN</i> if a required authorization callback is not set.
<br/>
<i>TSS2_ESYS_RC_*</i> possible error codes of ESAPI.
<br/>
<i>TSS2_FAPI_RC_GENERAL_FAILURE</i> if an internal error occured.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if a key was not found.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if the path is used in inappropriate context or contains illegal characters.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.
<br/>
<i>TSS2_FAPI_RC_AUTHORIZATION_FAILED</i> if the authorization attempt fails.
<br/>
<i>TSS2_FAPI_RC_POLICY_UNKNOWN</i> if policy search for a certain policy digest was not successful.
<br/>
<i>TSS2_FAPI_RC_PATH_ALREADY_EXISTS</i> if the object already exists in object store.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
