---
title: "Fapi_Quote(3)"
name: "fapi_quote"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_quote/"
description: "Fapi_Quote – Fapi_Quote"
---

<p>Fapi_Quote – Fapi_Quote</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_Quote (FAPI_CONTEXT *context, uint32_t *pcrList, size_t pcrListSize, char const *keyPath, char const *quoteType, uint8_t const *qualifyingData, size_t qualifyingDataSize, char **quoteInfo, uint8_t **signature, size_t *signatureSize, char **pcrLog, char **certificate)
TSS2_RC Fapi_Quote_Async (FAPI_CONTEXT *context, uint32_t *pcrList, size_t pcrListSize, char const *keyPath, char const *quoteType, uint8_t const *qualifyingData, size_t qualifyingDataSize)
TSS2_RC Fapi_Quote_Finish (FAPI_CONTEXT *context, char **quoteInfo, uint8_t **signature, size_t *signatureSize, char **pcrLog, char **certificate)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke Quote either as one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_Quote (<b>FAPI_CONTEXT</b> * context, uint32_t * pcrList, size_t pcrListSize, char const * keyPath, char const * quoteType, uint8_t const * qualifyingData, size_t qualifyingDataSize, char ** quoteInfo, uint8_t ** signature, size_t * signatureSize, char ** pcrLog, char ** certificate)</h3>
<p>One-Call function for Fapi_Quote</p>

<p>Given a set of PCRs and a restricted signing key, it will sign those PCRs and return the quote.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>pcrList</i> The list of PCRs that are to be quoted
<br/>
<i>pcrListSize</i> The size of pcrList in bytes
<br/>
<i>keyPath</i> The path to the signing key
<br/>
<i>quoteType</i> The type of quote. May be NULL
<br/>
<i>qualifyingData</i> A nonce provided by the caller. May be NULL
<br/>
<i>qualifyingDataSize</i> The size of qualifyingData in bytes. Must be 0 if qualifyingData is NULL
<br/>
<i>quoteInfo</i> A JSON-encoded structure holding the inputs to the quote operation
<br/>
<i>signature</i> The signature of the PCRs
<br/>
<i>signatureSize</i> The size of the signature in bytes. May be NULL
<br/>
<i>pcrLog</i> The log of the PCR. May be NULL
<br/>
<i>certificate</i> The certificate associated with the signing key. May be NULL</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, pcrList, keyPath, quoteInfo or signature is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if path does not map to a FAPI entity.
<br/>
<i>TSS2_FAPI_RC_BAD_KEY</i> if the entity at path is not a key, or is a key that is unsuitable for the requested operation.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if qualifyingData is invalid or if qualifyingDataSize is zero.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_NO_TPM</i> if FAPI was initialized in no-TPM-mode via its config file.
<br/>
<i>TSS2_FAPI_RC_TRY_AGAIN</i> if an I/O operation is not finished yet and this function needs to be called again.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.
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
<i>TSS2_FAPI_RC_BAD_PATH</i> if the path is used in inappropriate context or contains illegal characters.</p> <h3>TSS2_RC Fapi_Quote_Async (<b>FAPI_CONTEXT</b> * context, uint32_t * pcrList, size_t pcrListSize, char const * keyPath, char const * quoteType, uint8_t const * qualifyingData, size_t qualifyingDataSize)</h3>
<p>Asynchronous function for Fapi_Quote</p>

<p>Given a set of PCRs and a restricted signing key, it will sign those PCRs and return the quote.</p>

<p>Call Fapi_Quote_Finish to finish the execution of this command.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>pcrList</i> The list of PCRs that are to be quoted
<br/>
<i>pcrListSize</i> The size of pcrList in bytes
<br/>
<i>keyPath</i> The path to the signing key
<br/>
<i>quoteType</i> The type of quote. May be NULL
<br/>
<i>qualifyingData</i> A nonce provided by the caller. May be NULL
<br/>
<i>qualifyingDataSize</i> The size of qualifyingData in bytes. Must be 0 if qualifyingData is NULL</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, pcrList or keyPath is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if path does not map to a FAPI entity.
<br/>
<i>TSS2_FAPI_RC_BAD_KEY</i> if the entity at path is not a key, or is a key that is unsuitable for the requested operation.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if pcrListSize is 0, qualifyingData is invalid or if qualifyingDataSize is zero.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_NO_TPM</i> if FAPI was initialized in no-TPM-mode via its config file.</p> <h3>TSS2_RC Fapi_Quote_Finish (<b>FAPI_CONTEXT</b> * context, char ** quoteInfo, uint8_t ** signature, size_t * signatureSize, char ** pcrLog, char ** certificate)</h3>
<p>Asynchronous finish function for Fapi_Quote</p>

<p>This function should be called after a previous Fapi_Quote_Async.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>quoteInfo</i> A JSON-encoded structure holding the inputs to the quote operation
<br/>
<i>signature</i> The signature of the PCRs
<br/>
<i>signatureSize</i> The size of the signature in bytes. May be NULL
<br/>
<i>pcrLog</i> The log of the PCR. May be NULL
<br/>
<i>certificate</i> The certificate associated with the signing key. May be NULL</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, quoteInfor or signature is NULL.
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
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if a key was not found.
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
<i>TSS2_FAPI_RC_BAD_PATH</i> if the path is used in inappropriate context or contains illegal characters.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
