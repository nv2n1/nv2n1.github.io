---
title: "Fapi_Sign(3)"
name: "fapi_sign"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_sign/"
description: "Fapi_Sign – Fapi_Sign"
---

<p>Fapi_Sign – Fapi_Sign</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_Sign (FAPI_CONTEXT *context, char const *keyPath, char const *padding, uint8_t const *digest, size_t digestSize, uint8_t **signature, size_t *signatureSize, char **publicKey, char **certificate)
TSS2_RC Fapi_Sign_Async (FAPI_CONTEXT *context, char const *keyPath, char const *padding, uint8_t const *digest, size_t digestSize)
TSS2_RC Fapi_Sign_Finish (FAPI_CONTEXT *context, uint8_t **signature, size_t *signatureSize, char **publicKey, char **certificate)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke Sign either as one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_Sign (<b>FAPI_CONTEXT</b> * context, char const * keyPath, char const * padding, uint8_t const * digest, size_t digestSize, uint8_t ** signature, size_t * signatureSize, char ** publicKey, char ** certificate)</h3>
<p>One-Call function for Fapi_Sign</p>

<p>Uses a key, identified by its path, to sign a digest and puts the result in a TPM2B bytestream.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>keyPath</i> The path of the signature key
<br/>
<i>padding</i> A padding algorithm. Must be either &quot;RSA_SSA&quot; or &quot;RSA_PSS&quot; or NULL
<br/>
<i>digest</i> The digest to sign. Must be already hashed
<br/>
<i>digestSize</i> The size of the digest in bytes
<br/>
<i>signature</i> The signature
<br/>
<i>signatureSize</i> The size of signature in bytes. May be NULL
<br/>
<i>publicKey</i> The public key that can be used to verify signature in PEM format. May be NULL
<br/>
<i>certificate</i> The certificate associated with the signing key in PEM format. May be NULL</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, keyPath, digest or signature is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if keyPath does not map to a FAPI key.
<br/>
<i>TSS2_FAPI_RC_BAD_KEY</i> if the object at keyPath is not a key, or is a key that is unsuitable for the requested operation.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if the digestSize is zero.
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
<i>TSS2_FAPI_RC_BAD_PATH</i> if the path is used in inappropriate context or contains illegal characters.</p> <h3>TSS2_RC Fapi_Sign_Async (<b>FAPI_CONTEXT</b> * context, char const * keyPath, char const * padding, uint8_t const * digest, size_t digestSize)</h3>
<p>Asynchronous function for Fapi_Sign</p>

<p>Uses a key, identified by its path, to sign a digest and puts the result in a TPM2B bytestream.</p>

<p>Call Fapi_Sign_Finish to finish the execution of this command.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>keyPath</i> The path of the signature key
<br/>
<i>padding</i> A padding algorithm. Must be either &quot;RSA_SSA&quot; or &quot;RSA_PSS&quot; or NULL
<br/>
<i>digest</i> The digest to sign. Must be already hashed
<br/>
<i>digestSize</i> The size of the digest in bytes</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, keyPath or digest is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if keyPath does not map to a FAPI key.
<br/>
<i>TSS2_FAPI_RC_BAD_KEY</i> if the object at keyPath is not a key, or is a key that is unsuitable for the requested operation.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if the digestSize is zero.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_NO_TPM</i> if FAPI was initialized in no-TPM-mode via its config file.</p> <h3>TSS2_RC Fapi_Sign_Finish (<b>FAPI_CONTEXT</b> * context, uint8_t ** signature, size_t * signatureSize, char ** publicKey, char ** certificate)</h3>
<p>Asynchronous finish function for Fapi_Sign</p>

<p>This function should be called after a previous Fapi_Sign_Async.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>signature</i> The signature
<br/>
<i>signatureSize</i> The size of signature in bytes. May be NULL
<br/>
<i>publicKey</i> The public key that can be used to verify signature in PEM format. May be NULL
<br/>
<i>certificate</i> The certificate associated with the signing key in PEM format. May be NULL</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context or signature is NULL.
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
<i>TSS2_FAPI_RC_PATH_NOT_FOUND</i> if a FAPI object path was not found during authorization.
<br/>
<i>TSS2_FAPI_RC_KEY_NOT_FOUND</i> if a key was not found.
<br/>
<i>TSS2_FAPI_RC_BAD_VALUE</i> if an invalid value was passed into the function.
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
