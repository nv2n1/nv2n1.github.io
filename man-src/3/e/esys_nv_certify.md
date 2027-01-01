---
title: "Esys_NV_Certify(3)"
name: "esys_nv_certify"
section: "3"
letter: "e"
url: "/docs/linux/man/3-esys_nv_certify/"
description: "Esys_NV_Certify – The ESAPI function for the TPM2_NV_Certify command."
---

<p>Esys_NV_Certify – The ESAPI function for the TPM2_NV_Certify command.</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Esys_NV_Certify_Async (ESYS_CONTEXT *esysContext, ESYS_TR signHandle, ESYS_TR authHandle, ESYS_TR nvIndex, ESYS_TR shandle1, ESYS_TR shandle2, ESYS_TR shandle3, const TPM2B_DATA *qualifyingData, const TPMT_SIG_SCHEME *inScheme, UINT16 size, UINT16 offset)
TSS2_RC Esys_NV_Certify (ESYS_CONTEXT *esysContext, ESYS_TR signHandle, ESYS_TR authHandle, ESYS_TR nvIndex, ESYS_TR shandle1, ESYS_TR shandle2, ESYS_TR shandle3, const TPM2B_DATA *qualifyingData, const TPMT_SIG_SCHEME *inScheme, UINT16 size, UINT16 offset, TPM2B_ATTEST **certifyInfo, TPMT_SIGNATURE **signature)
TSS2_RC Esys_NV_Certify_Finish (ESYS_CONTEXT *esysContext, TPM2B_ATTEST **certifyInfo, TPMT_SIGNATURE **signature)</code></pre><h2>Detailed Description</h2>
<p>ESAPI function to invoke the TPM2_NV_Certify command either as a one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Esys_NV_Certify (<b>ESYS_CONTEXT</b> * esysContext, <b>ESYS_TR</b> signHandle, <b>ESYS_TR</b> authHandle, <b>ESYS_TR</b> nvIndex, <b>ESYS_TR</b> shandle1, <b>ESYS_TR</b> shandle2, <b>ESYS_TR</b> shandle3, const TPM2B_DATA * qualifyingData, const TPMT_SIG_SCHEME * inScheme, UINT16 size, UINT16 offset, TPM2B_ATTEST ** certifyInfo, TPMT_SIGNATURE ** signature)</h3>
<p>One-Call function for TPM2_NV_Certify</p>

<p>This function invokes the TPM2_NV_Certify command in a one-call variant. This means the function will block until the TPM response is available. All input parameters are const. The memory for non-simple output parameters is allocated by the function implementation.</p>

<p><b>Parameters</b></p>
<p><i>esysContext</i> The <b>ESYS_CONTEXT</b>.
<br/>
<i>signHandle</i> Handle of the key used to sign the attestation structure.
<br/>
<i>authHandle</i> Handle indicating the source of the authorization value for the NV Index.
<br/>
<i>nvIndex</i> Index for the area to be certified.
<br/>
<i>shandle1</i> Session handle for authorization of signHandle
<br/>
<i>shandle2</i> Session handle for authorization of authHandle
<br/>
<i>shandle3</i> Third session handle.
<br/>
<i>qualifyingData</i> User-provided qualifying data.
<br/>
<i>inScheme</i> TPM2_Signing scheme to use if the scheme for signHandle is TPM2_ALG_NULL.
<br/>
<i>size</i> Number of octets to certify.
<br/>
<i>offset</i> Octet offset into the area.
<br/>
<i>certifyInfo</i> The structure that was signed. (callee-allocated)
<br/>
<i>signature</i> The asymmetric signature over certifyInfo using the key referenced by signHandle. (callee-allocated)</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if the esysContext or required input pointers or required output handle references are NULL.
<br/>
<i>TSS2_ESYS_RC_BAD_CONTEXT</i> if esysContext corruption is detected.
<br/>
<i>TSS2_ESYS_RC_MEMORY</i> if the ESAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_ESYS_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_ESYS_RC_INSUFFICIENT_RESPONSE</i> if the TPM's response does not at least contain the tag, response length, and response code.
<br/>
<i>TSS2_ESYS_RC_MALFORMED_RESPONSE</i> if the TPM's response is corrupted.
<br/>
<i>TSS2_ESYS_RC_RSP_AUTH_FAILED</i> if the response HMAC from the TPM did not verify.
<br/>
<i>TSS2_ESYS_RC_MULTIPLE_DECRYPT_SESSIONS</i> if more than one session has the 'decrypt' attribute bit set.
<br/>
<i>TSS2_ESYS_RC_MULTIPLE_ENCRYPT_SESSIONS</i> if more than one session has the 'encrypt' attribute bit set.
<br/>
<i>TSS2_ESYS_RC_BAD_TR</i> if any of the <b>ESYS_TR</b> objects are unknown to the <b>ESYS_CONTEXT</b> or are of the wrong type or if required <b>ESYS_TR</b> objects are ESYS_TR_NONE.
<br/>
<i>TSS2_RCs</i> produced by lower layers of the software stack may be returned to the caller unaltered unless handled internally.</p> <h3>TSS2_RC Esys_NV_Certify_Async (<b>ESYS_CONTEXT</b> * esysContext, <b>ESYS_TR</b> signHandle, <b>ESYS_TR</b> authHandle, <b>ESYS_TR</b> nvIndex, <b>ESYS_TR</b> shandle1, <b>ESYS_TR</b> shandle2, <b>ESYS_TR</b> shandle3, const TPM2B_DATA * qualifyingData, const TPMT_SIG_SCHEME * inScheme, UINT16 size, UINT16 offset)</h3>
<p>Asynchronous function for TPM2_NV_Certify</p>

<p>This function invokes the TPM2_NV_Certify command in a asynchronous variant. This means the function will return as soon as the command has been sent downwards the stack to the TPM. All input parameters are const. In order to retrieve the TPM's response call Esys_NV_Certify_Finish.</p>

<p><b>Parameters</b></p>
<p><i>esysContext</i> The <b>ESYS_CONTEXT</b>.
<br/>
<i>signHandle</i> Handle of the key used to sign the attestation structure.
<br/>
<i>authHandle</i> Handle indicating the source of the authorization value for the NV Index.
<br/>
<i>nvIndex</i> Index for the area to be certified.
<br/>
<i>shandle1</i> Session handle for authorization of signHandle
<br/>
<i>shandle2</i> Session handle for authorization of authHandle
<br/>
<i>shandle3</i> Third session handle.
<br/>
<i>qualifyingData</i> User-provided qualifying data.
<br/>
<i>inScheme</i> TPM2_Signing scheme to use if the scheme for signHandle is TPM2_ALG_NULL.
<br/>
<i>size</i> Number of octets to certify.
<br/>
<i>offset</i> Octet offset into the area.</p>
<p><b>Return values</b></p>
<p><i>ESYS_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if the esysContext or required input pointers or required output handle references are NULL.
<br/>
<i>TSS2_ESYS_RC_BAD_CONTEXT</i> if esysContext corruption is detected.
<br/>
<i>TSS2_ESYS_RC_MEMORY</i> if the ESAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_RCs</i> produced by lower layers of the software stack may be returned to the caller unaltered unless handled internally.
<br/>
<i>TSS2_ESYS_RC_MULTIPLE_DECRYPT_SESSIONS</i> if more than one session has the 'decrypt' attribute bit set.
<br/>
<i>TSS2_ESYS_RC_MULTIPLE_ENCRYPT_SESSIONS</i> if more than one session has the 'encrypt' attribute bit set.
<br/>
<i>TSS2_ESYS_RC_BAD_TR</i> if any of the <b>ESYS_TR</b> objects are unknown to the <b>ESYS_CONTEXT</b> or are of the wrong type or if required <b>ESYS_TR</b> objects are ESYS_TR_NONE.</p> <h3>TSS2_RC Esys_NV_Certify_Finish (<b>ESYS_CONTEXT</b> * esysContext, TPM2B_ATTEST ** certifyInfo, TPMT_SIGNATURE ** signature)</h3>
<p>Asynchronous finish function for TPM2_NV_Certify</p>

<p>This function returns the results of a TPM2_NV_Certify command invoked via Esys_NV_Certify_Finish. All non-simple output parameters are allocated by the function's implementation. NULL can be passed for every output parameter if the value is not required.</p>

<p><b>Parameters</b></p>
<p><i>esysContext</i> The <b>ESYS_CONTEXT</b>.
<br/>
<i>certifyInfo</i> The structure that was signed. (callee-allocated)
<br/>
<i>signature</i> The asymmetric signature over certifyInfo using the key referenced by signHandle. (callee-allocated)</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> on success
<br/>
<i>ESYS_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_ESYS_RC_BAD_REFERENCE</i> if the esysContext or required input pointers or required output handle references are NULL.
<br/>
<i>TSS2_ESYS_RC_BAD_CONTEXT</i> if esysContext corruption is detected.
<br/>
<i>TSS2_ESYS_RC_MEMORY</i> if the ESAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_ESYS_RC_BAD_SEQUENCE</i> if the context has an asynchronous operation already pending.
<br/>
<i>TSS2_ESYS_RC_TRY_AGAIN</i> if the timeout counter expires before the TPM response is received.
<br/>
<i>TSS2_ESYS_RC_INSUFFICIENT_RESPONSE</i> if the TPM's response does not at least contain the tag, response length, and response code.
<br/>
<i>TSS2_ESYS_RC_RSP_AUTH_FAILED</i> if the response HMAC from the TPM did not verify.
<br/>
<i>TSS2_ESYS_RC_MALFORMED_RESPONSE</i> if the TPM's response is corrupted.
<br/>
<i>TSS2_RCs</i> produced by lower layers of the software stack may be returned to the caller unaltered unless handled internally.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
