---
title: "Fapi_GetAppData(3)"
name: "fapi_getappdata"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_getappdata/"
description: "Fapi_GetAppData – Fapi_GetAppData"
---

<p>Fapi_GetAppData – Fapi_GetAppData</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_GetAppData (FAPI_CONTEXT *context, char const *path, uint8_t **appData, size_t *appDataSize)
TSS2_RC Fapi_GetAppData_Async (FAPI_CONTEXT *context, char const *path)
TSS2_RC Fapi_GetAppData_Finish (FAPI_CONTEXT *context, uint8_t **appData, size_t *appDataSize)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke GetAppData either as one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_GetAppData (<b>FAPI_CONTEXT</b> * context, char const * path, uint8_t ** appData, size_t * appDataSize)</h3>
<p>One-Call function for Fapi_GetAppData</p>

<p>Every object has a description field that can be retrieved in order to obtain additional information in its &quot;path&quot; entry.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>path</i> The path to the object for which the appData is returned
<br/>
<i>appData</i> A copy of the appData. May be NULL (callee-allocated)
<br/>
<i>appDataSize</i> The size of the returned AppData. May be NULL</p>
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
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.</p> <h3>TSS2_RC Fapi_GetAppData_Async (<b>FAPI_CONTEXT</b> * context, char const * path)</h3>
<p>Asynchronous function for Fapi_GetAppData</p>

<p>Every object has a description field that can be retrieved in order to obtain additional information in its &quot;path&quot; entry.</p>

<p>Call Fapi_GetAppData_Finish to finish the execution of this command.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>path</i> The path to the object for which the appData is returned</p>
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
<i>TSS2_FAPI_RC_NO_TPM</i> if FAPI was initialized in no-TPM-mode via its config file.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if a key was not found.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.</p> <h3>TSS2_RC Fapi_GetAppData_Finish (<b>FAPI_CONTEXT</b> * context, uint8_t ** appData, size_t * appDataSize)</h3>
<p>Asynchronous finish function for Fapi_GetAppData</p>

<p>This function should be called after a previous Fapi_GetAppData_Async.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>appData</i> A copy of the appData. May be Null (callee-allocated)
<br/>
<i>appDataSize</i> The size of the returned AppData. May be NULL</p>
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
