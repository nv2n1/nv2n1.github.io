---
title: "Fapi_VerifySignature(3)"
name: "fapi_verifysignature"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_verifysignature/"
description: "Fapi_VerifySignature – Fapi_VerifySignature"
---

<p>Fapi_VerifySignature – Fapi_VerifySignature</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_VerifySignature (FAPI_CONTEXT *context, char const *keyPath, uint8_t const *digest, size_t digestSize, uint8_t const *signature, size_t signatureSize)
TSS2_RC Fapi_VerifySignature_Async (FAPI_CONTEXT *context, char const *keyPath, uint8_t const *digest, size_t digestSize, uint8_t const *signature, size_t signatureSize)
TSS2_RC Fapi_VerifySignature_Finish (FAPI_CONTEXT *context)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke VerifySignature either as one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_VerifySignature (<b>FAPI_CONTEXT</b> * context, char const * keyPath, uint8_t const * digest, size_t digestSize, uint8_t const * signature, size_t signatureSize)</h3>
<p>One-Call function for Fapi_VerifySignature</p>

<p>Verifies a signature using a public key found in a keyPath.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>keyPath</i> The path to the verification public key
<br/>
<i>digest</i> The that was signed. Must be already hashed
<br/>
<i>digestSize</i> the size of digest in bytes
<br/>
<i>signature</i> The signature to be verified
<br/>
<i>signatureSize</i> The size of signature in bytes</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, keyPath, signature, or digest is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if keyPath does not map to a FAPI object.
<br/>
<i>TSS2_FAPI_RC_BAD_KEY</i> if the object at publicKeyPath is not a key, or is a key that is unsuitable for the requested operation.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if signature is invalid (has the wrong format) or if digestSize is zero.
<br/>
<i>TSS2_FAPI_RC_SIGNATURE_VERIFICATION_FAILED</i> if the signature fails to verify.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.
<br/>
<i>TSS2_FAPI_RC_TRY_AGAIN</i> if an I/O operation is not finished yet and this function needs to be called again.
<br/>
<i>TSS2_FAPI_RC_GENERAL_FAILURE</i> if an internal error occurred.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if the path is used in inappropriate context or contains illegal characters.</p> <h3>TSS2_RC Fapi_VerifySignature_Async (<b>FAPI_CONTEXT</b> * context, char const * keyPath, uint8_t const * digest, size_t digestSize, uint8_t const * signature, size_t signatureSize)</h3>
<p>Asynchronous function for Fapi_VerifySignature</p>

<p>Verifies a signature using a public key found in a keyPath.</p>

<p>Call Fapi_VerifySignature_Finish to finish the execution of this command.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>keyPath</i> The path to the verification public key
<br/>
<i>digest</i> The that was signed. Must be already hashed
<br/>
<i>digestSize</i> the size of digest in bytes
<br/>
<i>signature</i> The signature to be verified
<br/>
<i>signatureSize</i> The size of signature in bytes</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, keyPath, signature, or digest is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if keyPath does not map to a FAPI object.
<br/>
<i>TSS2_FAPI_RC_BAD_KEY</i> if the object at publicKeyPath is not a key, or is a key that is unsuitable for the requested operation.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if signature is invalid (has the wrong format) or if digestSize is zero.
<br/>
<i>TSS2_FAPI_RC_SIGNATURE_VERIFICATION_FAILED</i> if the signature fails to verify.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.
<br/>
<i>TSS2_FAPI_RC_NOT_PROVISIONED</i> FAPI was not provisioned.
<br/>
<i>TSS2_FAPI_RC_BAD_PATH</i> if the path is used in inappropriate context or contains illegal characters.</p> <h3>TSS2_RC Fapi_VerifySignature_Finish (<b>FAPI_CONTEXT</b> * context)</h3>
<p>Asynchronous finish function for Fapi_VerifySignature</p>

<p>This function should be called after a previous Fapi_VerifySignature_Async.</p>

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
<i>TSS2_FAPI_RC_GENERAL_FAILURE</i> if an internal error occurred.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
<br/>
<i>TSS2_FAPI_RC_SIGNATURE_VERIFICATION_FAILED</i> if the signature could not be verified</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
