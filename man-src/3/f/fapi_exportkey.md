---
title: "Fapi_ExportKey(3)"
name: "fapi_exportkey"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_exportkey/"
description: "Fapi_ExportKey – Fapi_ExportKey"
---

<p>Fapi_ExportKey – Fapi_ExportKey</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_ExportKey (FAPI_CONTEXT *context, char const *pathOfKeyToDuplicate, char const *pathToPublicKeyOfNewParent, char **exportedData)
TSS2_RC Fapi_ExportKey_Async (FAPI_CONTEXT *context, char const *pathOfKeyToDuplicate, char const *pathToPublicKeyOfNewParent)
TSS2_RC Fapi_ExportKey_Finish (FAPI_CONTEXT *context, char **exportedData)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke ExportKey either as one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_ExportKey (<b>FAPI_CONTEXT</b> * context, char const * pathOfKeyToDuplicate, char const * pathToPublicKeyOfNewParent, char ** exportedData)</h3>
<p>One-Call function for Fapi_ExportKey</p>

<p>Given a key it will (if the key is a storage key) duplicate the key and package up the duplicated key and all keys below it into a file ready to move to a new TPM.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>pathOfKeyToDuplicate</i> The path to the root of the subtree to export.
<br/>
<i>pathToPublicKeyOfNewParent</i> The path to the public key of the new parent. May be NULL
<br/>
<i>exportedData</i> The exported subtree</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, pathOfKeyToDuplicate or exportedData is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if pathOfKeyToDuplicate or pathToPublicKeyOfNewParent does not map to a . FAPI object.
<br/>
<i>TSS2_FAPI_RC_BAD_KEY</i> if the key at pathToPublicKeyOfNewParent is not suitable for the requeste operation.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_DUPLICABLE</i> if the key is not a duplicable key.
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
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if a path is used in inappropriate context or contains illegal characters.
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
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.</p> <h3>TSS2_RC Fapi_ExportKey_Async (<b>FAPI_CONTEXT</b> * context, char const * pathOfKeyToDuplicate, char const * pathToPublicKeyOfNewParent)</h3>
<p>Asynchronous function for Fapi_ExportKey</p>

<p>Given a key it will (if the key is a storage key) duplicate the key and package up the duplicated key and all keys below it into a file ready to move to a new TPM.</p>

<p>Call Fapi_ExportKey_Finish to finish the execution of this command.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>pathOfKeyToDuplicate</i> The path to the root of the subtree to export.
<br/>
<i>pathToPublicKeyOfNewParent</i> The path to the public key of the new parent</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context or pathOfKeyToDuplicate is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if pathOfKeyToDuplicate or pathToPublicKeyOfNewParent does not map to a . FAPI object.
<br/>
<i>TSS2_FAPI_RC_BAD_KEY</i> if the key at pathToPublicKeyOfNewParent is not suitable for the requeste operation.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_DUPLICABLE</i> if the key is not a duplicable key.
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
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if the path is used in inappropriate context or contains illegal characters.</p> <h3>TSS2_RC Fapi_ExportKey_Finish (<b>FAPI_CONTEXT</b> * context, char ** exportedData)</h3>
<p>Asynchronous finish function for Fapi_ExportKey</p>

<p>This function should be called after a previous Fapi_ExportKey_Async.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>exportedData</i> The exported subtree</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context or exportedData is NULL.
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
<i>TSS2_FAPI_RC_NO_TPM</i> if FAPI was initialized in no-TPM-mode via its config file.
<br/>
<i>TSS2_ESYS_RC_*</i> possible error codes of ESAPI.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
