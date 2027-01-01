---
title: "Fapi_PcrRead(3)"
name: "fapi_pcrread"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_pcrread/"
description: "Fapi_PcrRead – Fapi_PcrRead"
---

<p>Fapi_PcrRead – Fapi_PcrRead</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_PcrRead (FAPI_CONTEXT *context, uint32_t pcrIndex, uint8_t **pcrValue, size_t *pcrValueSize, char **pcrLog)
TSS2_RC Fapi_PcrRead_Async (FAPI_CONTEXT *context, uint32_t pcrIndex)
TSS2_RC Fapi_PcrRead_Finish (FAPI_CONTEXT *context, uint8_t **pcrValue, size_t *pcrValueSize, char **pcrLog)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke PcrRead either as one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_PcrRead (<b>FAPI_CONTEXT</b> * context, uint32_t pcrIndex, uint8_t ** pcrValue, size_t * pcrValueSize, char ** pcrLog)</h3>
<p>One-Call function for Fapi_PcrRead</p>

<p>Reads from a given PCR and returns the value and the event log.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>pcrIndex</i> The index of the PCR to read
<br/>
<i>pcrValue</i> The value of the PCR. May be NULL
<br/>
<i>pcrValueSize</i> The size of value in bytes. May be NULL
<br/>
<i>pcrLog</i> The PCR log. May be NULL</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, pcrValue or pcrValueSize is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if pcrIndex is invalid.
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
<i>TSS2_FAPI_RC_AUTHORIZATION_FAILED</i> if the authorization attempt fails.
<br/>
<i>TSS2_FAPI_RC_GENERAL_FAILURE</i> if an internal error occurred.
<br/>
<i>TSS2_FAPI_RC_POLICY_UNKNOWN</i> if policy search for a certain policy digest was not successful.
<br/>
<i>TSS2_FAPI_RC_NO_CERT</i> if an error did occur during certificate downloading.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if a key was not found.
<br/>
<i>TSS2_ESYS_RC_*</i> possible error codes of ESAPI.</p> <h3>TSS2_RC Fapi_PcrRead_Async (<b>FAPI_CONTEXT</b> * context, uint32_t pcrIndex)</h3>
<p>Asynchronous function for Fapi_PcrRead</p>

<p>Reads from a given PCR and returns the value and the event log.</p>

<p>Call Fapi_PcrRead_Finish to finish the execution of this command.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>pcrIndex</i> The index of the PCR to read</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if pcrIndex is invalid.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_NO_TPM</i> if FAPI was initialized in no-TPM-mode via its config file.
<br/>
<i>TSS2_ESYS_RC_*</i> possible error codes of ESAPI.</p> <h3>TSS2_RC Fapi_PcrRead_Finish (<b>FAPI_CONTEXT</b> * context, uint8_t ** pcrValue, size_t * pcrValueSize, char ** pcrLog)</h3>
<p>Asynchronous finish function for Fapi_PcrRead</p>

<p>This function should be called after a previous Fapi_PcrRead_Async.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>pcrValue</i> The value of the PCR. May be NULL
<br/>
<i>pcrValueSize</i> The size of value in bytes. May be NULL
<br/>
<i>pcrLog</i> The PCR log. May be NULL</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, pcrValue or pcrValueSize is NULL.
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
<i>TSS2_ESYS_RC_*</i> possible error codes of ESAPI.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
