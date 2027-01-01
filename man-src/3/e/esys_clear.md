---
title: "Esys_Clear(3)"
name: "esys_clear"
section: "3"
letter: "e"
url: "/docs/linux/man/3-esys_clear/"
description: "Esys_Clear – The ESAPI function for the TPM2_Clear command."
---

<p>Esys_Clear – The ESAPI function for the TPM2_Clear command.</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Esys_Clear_Async (ESYS_CONTEXT *esysContext, ESYS_TR authHandle, ESYS_TR shandle1, ESYS_TR shandle2, ESYS_TR shandle3)</code></pre><h2>Detailed Description</h2>
<p>ESAPI function to invoke the TPM2_Clear command either as a one-call or in an asynchronous manner.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Esys_Clear_Async (<b>ESYS_CONTEXT</b> * esysContext, <b>ESYS_TR</b> authHandle, <b>ESYS_TR</b> shandle1, <b>ESYS_TR</b> shandle2, <b>ESYS_TR</b> shandle3)</h3>
<p>Asynchronous function for TPM2_Clear</p>

<p>This function invokes the TPM2_Clear command in a asynchronous variant. This means the function will return as soon as the command has been sent downwards the stack to the TPM. All input parameters are const. In order to retrieve the TPM's response call Esys_Clear_Finish.</p>

<p><b>Parameters</b></p>
<p><i>esysContext</i> The <b>ESYS_CONTEXT</b>.
<br/>
<i>authHandle</i> TPM2_RH_LOCKOUT or TPM2_RH_PLATFORM+{PP}.
<br/>
<i>shandle1</i> Session handle for authorization of authHandle
<br/>
<i>shandle2</i> Second session handle.
<br/>
<i>shandle3</i> Third session handle.</p>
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
<i>TSS2_ESYS_RC_BAD_TR</i> if any of the <b>ESYS_TR</b> objects are unknown to the <b>ESYS_CONTEXT</b> or are of the wrong type or if required <b>ESYS_TR</b> objects are ESYS_TR_NONE.
<br/>
<i>TSS2_ESYS_RC_NO_DECRYPT_PARAM</i> if one of the sessions has the 'decrypt' attribute set and the command does not support encryption of the first command parameter.
<br/>
<i>TSS2_ESYS_RC_NO_ENCRYPT_PARAM</i> if one of the sessions has the 'encrypt' attribute set and the command does not support encryption of the first response parameter.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
