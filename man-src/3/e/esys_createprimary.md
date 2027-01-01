---
title: "Esys_CreatePrimary(3)"
name: "esys_createprimary"
section: "3"
letter: "e"
url: "/docs/linux/man/3-esys_createprimary/"
description: "Esys_CreatePrimary – The ESAPI function for the TPM2_CreatePrimary command."
---

<p>Esys_CreatePrimary – The ESAPI function for the TPM2_CreatePrimary command.</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Esys_CreatePrimary_Async (ESYS_CONTEXT *esysContext, ESYS_TR primaryHandle, ESYS_TR shandle1, ESYS_TR shandle2, ESYS_TR shandle3, const TPM2B_SENSITIVE_CREATE *inSensitive, const TPM2B_PUBLIC *inPublic, const TPM2B_DATA *outsideInfo, const TPML_PCR_SELECTION *creationPCR)
TSS2_RC Esys_CreatePrimary (ESYS_CONTEXT *esysContext, ESYS_TR primaryHandle, ESYS_TR shandle1, ESYS_TR shandle2, ESYS_TR shandle3, const TPM2B_SENSITIVE_CREATE *inSensitive, const TPM2B_PUBLIC *inPublic, const TPM2B_DATA *outsideInfo, const TPML_PCR_SELECTION *creationPCR, ESYS_TR *objectHandle, TPM2B_PUBLIC **outPublic, TPM2B_CREATION_DATA **creationData, TPM2B_DIGEST **creationHash, TPMT_TK_CREATION **creationTicket)
TSS2_RC Esys_CreatePrimary_Finish (ESYS_CONTEXT *esysContext, ESYS_TR *objectHandle, TPM2B_PUBLIC **outPublic, TPM2B_CREATION_DATA **creationData, TPM2B_DIGEST **creationHash, TPMT_TK_CREATION **creationTicket)</code></pre><h2>Detailed Description</h2>
<p>ESAPI function to invoke the TPM2_CreatePrimary command either as a one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Esys_CreatePrimary (<b>ESYS_CONTEXT</b> * esysContext, <b>ESYS_TR</b> primaryHandle, <b>ESYS_TR</b> shandle1, <b>ESYS_TR</b> shandle2, <b>ESYS_TR</b> shandle3, const TPM2B_SENSITIVE_CREATE * inSensitive, const TPM2B_PUBLIC * inPublic, const TPM2B_DATA * outsideInfo, const TPML_PCR_SELECTION * creationPCR, <b>ESYS_TR</b> * objectHandle, TPM2B_PUBLIC ** outPublic, TPM2B_CREATION_DATA ** creationData, TPM2B_DIGEST ** creationHash, TPMT_TK_CREATION ** creationTicket)</h3>
<p>One-Call function for TPM2_CreatePrimary</p>

<p>This function invokes the TPM2_CreatePrimary command in a one-call variant. This means the function will block until the TPM response is available. All input parameters are const. The memory for non-simple output parameters is allocated by the function implementation.</p>

<p><b>Parameters</b></p>
<p><i>esysContext</i> The <b>ESYS_CONTEXT</b>.
<br/>
<i>primaryHandle</i> TPM2_RH_ENDORSEMENT, TPM2_RH_OWNER, TPM2_RH_PLATFORM+{PP}, or TPM2_RH_NULL.
<br/>
<i>shandle1</i> Session handle for authorization of primaryHandle
<br/>
<i>shandle2</i> Second session handle.
<br/>
<i>shandle3</i> Third session handle.
<br/>
<i>inSensitive</i> The sensitive data, see TPM 2.0 Part 1 Sensitive Values.
<br/>
<i>inPublic</i> The public template.
<br/>
<i>outsideInfo</i> Data that will be included in the creation data for this object to provide permanent, verifiable linkage between this object and some object owner data.
<br/>
<i>creationPCR</i> PCR that will be used in creation data.
<br/>
<i>outPublic</i> The public portion of the created object. (callee-allocated)
<br/>
<i>creationData</i> Contains a TPMT_CREATION_DATA. (callee-allocated)
<br/>
<i>creationHash</i> Digest of creationData using nameAlg of outPublic. (callee-allocated)
<br/>
<i>creationTicket</i> Ticket used by TPM2_CertifyCreation() to validate that the creation data was produced by the TPM. (callee-allocated)
<br/>
<i>objectHandle</i> <b>ESYS_TR</b> handle of ESYS resource for TPM2_HANDLE.</p>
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
<i>TSS2_RCs</i> produced by lower layers of the software stack may be returned to the caller unaltered unless handled internally.</p> <h3>TSS2_RC Esys_CreatePrimary_Async (<b>ESYS_CONTEXT</b> * esysContext, <b>ESYS_TR</b> primaryHandle, <b>ESYS_TR</b> shandle1, <b>ESYS_TR</b> shandle2, <b>ESYS_TR</b> shandle3, const TPM2B_SENSITIVE_CREATE * inSensitive, const TPM2B_PUBLIC * inPublic, const TPM2B_DATA * outsideInfo, const TPML_PCR_SELECTION * creationPCR)</h3>
<p>Asynchronous function for TPM2_CreatePrimary</p>

<p>This function invokes the TPM2_CreatePrimary command in a asynchronous variant. This means the function will return as soon as the command has been sent downwards the stack to the TPM. All input parameters are const. In order to retrieve the TPM's response call Esys_CreatePrimary_Finish.</p>

<p><b>Parameters</b></p>
<p><i>esysContext</i> The <b>ESYS_CONTEXT</b>.
<br/>
<i>primaryHandle</i> TPM2_RH_ENDORSEMENT, TPM2_RH_OWNER, TPM2_RH_PLATFORM+{PP}, or TPM2_RH_NULL.
<br/>
<i>shandle1</i> Session handle for authorization of primaryHandle
<br/>
<i>shandle2</i> Second session handle.
<br/>
<i>shandle3</i> Third session handle.
<br/>
<i>inSensitive</i> The sensitive data, see TPM 2.0 Part 1 Sensitive Values.
<br/>
<i>inPublic</i> The public template.
<br/>
<i>outsideInfo</i> Data that will be included in the creation data for this object to provide permanent, verifiable linkage between this object and some object owner data.
<br/>
<i>creationPCR</i> PCR that will be used in creation data.</p>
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
<i>TSS2_ESYS_RC_BAD_TR</i> if any of the <b>ESYS_TR</b> objects are unknown to the <b>ESYS_CONTEXT</b> or are of the wrong type or if required <b>ESYS_TR</b> objects are ESYS_TR_NONE.</p> <h3>TSS2_RC Esys_CreatePrimary_Finish (<b>ESYS_CONTEXT</b> * esysContext, <b>ESYS_TR</b> * objectHandle, TPM2B_PUBLIC ** outPublic, TPM2B_CREATION_DATA ** creationData, TPM2B_DIGEST ** creationHash, TPMT_TK_CREATION ** creationTicket)</h3>
<p>Asynchronous finish function for TPM2_CreatePrimary</p>

<p>This function returns the results of a TPM2_CreatePrimary command invoked via Esys_CreatePrimary_Finish. All non-simple output parameters are allocated by the function's implementation. NULL can be passed for every output parameter if the value is not required.</p>

<p><b>Parameters</b></p>
<p><i>esysContext</i> The <b>ESYS_CONTEXT</b>.
<br/>
<i>outPublic</i> The public portion of the created object. (callee-allocated)
<br/>
<i>creationData</i> Contains a TPMT_CREATION_DATA. (callee-allocated)
<br/>
<i>creationHash</i> Digest of creationData using nameAlg of outPublic. (callee-allocated)
<br/>
<i>creationTicket</i> Ticket used by TPM2_CertifyCreation() to validate that the creation data was produced by the TPM. (callee-allocated)
<br/>
<i>objectHandle</i> <b>ESYS_TR</b> handle of ESYS resource for TPM2_HANDLE.</p>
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
