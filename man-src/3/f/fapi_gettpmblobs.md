---
title: "Fapi_GetTpmBlobs(3)"
name: "fapi_gettpmblobs"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_gettpmblobs/"
description: "Fapi_GetTpmBlobs – Fapi_GetTpmBlobs"
---

<p>Fapi_GetTpmBlobs – Fapi_GetTpmBlobs</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_GetTpmBlobs (FAPI_CONTEXT *context, char const *path, uint8_t **tpm2bPublic, size_t *tpm2bPublicSize, uint8_t **tpm2bPrivate, size_t *tpm2bPrivateSize, char **policy)
TSS2_RC Fapi_GetTpmBlobs_Async (FAPI_CONTEXT *context, char const *path)
TSS2_RC Fapi_GetTpmBlobs_Finish (FAPI_CONTEXT *context, uint8_t **tpm2bPublic, size_t *tpm2bPublicSize, uint8_t **tpm2bPrivate, size_t *tpm2bPrivateSize, char **policy)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke GetTPMBlobs either as one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_GetTpmBlobs (<b>FAPI_CONTEXT</b> * context, char const * path, uint8_t ** tpm2bPublic, size_t * tpm2bPublicSize, uint8_t ** tpm2bPrivate, size_t * tpm2bPrivateSize, char ** policy)</h3>
<p>One-Call function for Fapi_GetTpmBlobs</p>

<p>Get the public and private blobs of a TPM object. They can be loaded with a lower-level API such as the SAPI or the ESAPI.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>path</i> The path to the key for which the blobs will be returned
<br/>
<i>tpm2bPublic</i> The returned public area of the object. May be NULL
<br/>
<i>tpm2bPublicSize</i> The size of tpm2bPublic in bytes. May be NULL
<br/>
<i>tpm2bPrivate</i> The returned private area of the object. May be NULL
<br/>
<i>tpm2bPrivateSize</i> The size of tpm2bPrivate in bytes. May be NULL
<br/>
<i>policy</i> The policy that is associated with the object encoded in JSON. May be NULL</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context or path is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if path does not map to a FAPI entity.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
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
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.</p> <h3>TSS2_RC Fapi_GetTpmBlobs_Async (<b>FAPI_CONTEXT</b> * context, char const * path)</h3>
<p>Asynchronous function for Fapi_GetTpmBlobs</p>

<p>Get the public and private blobs of a TPM object. They can be loaded with a lower-level API such as the SAPI or the ESAPI.</p>

<p>Call Fapi_GetTpmBlobs_Finish to finish the execution of this command.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>path</i> The path to the key for which the blobs will be returned</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context or path is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if path does not map to a FAPI entity.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if a key was not found.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.</p> <h3>TSS2_RC Fapi_GetTpmBlobs_Finish (<b>FAPI_CONTEXT</b> * context, uint8_t ** tpm2bPublic, size_t * tpm2bPublicSize, uint8_t ** tpm2bPrivate, size_t * tpm2bPrivateSize, char ** policy)</h3>
<p>Asynchronous finish function for Fapi_GetTpmBlobs</p>

<p>This function should be called after a previous Fapi_GetTpmBlobs_Async.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>tpm2bPublic</i> The returned public area of the object. May be NULL
<br/>
<i>tpm2bPublicSize</i> The size of tpm2bPublic in bytes. May be NULL
<br/>
<i>tpm2bPrivate</i> The returned private area of the object. May be NULL
<br/>
<i>tpm2bPrivateSize</i> The size of tpm2bPrivate in bytes. May be NULL
<br/>
<i>policy</i> The policy that is associated with the object encoded in JSON. May be NULL</p>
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
<i>TSS2_FAPI_RC_GENERAL_FAILURE</i> if an internal error occurred.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
