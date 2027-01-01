---
title: "Fapi_SetSignCB(3)"
name: "fapi_setsigncb"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_setsigncb/"
description: "Fapi_SetSignCB – Fapi_SetSignCB"
---

<p>Fapi_SetSignCB – Fapi_SetSignCB</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef TSS2_RC(* Fapi_CB_Sign) (char const *objectPath, char const *description, char const *publicKey, char const *publicKeyHint, uint32_t hashAlg, uint8_t const *dataToSign, size_t dataToSignSize, uint8_t const **signature, size_t *signatureSize, void *userData)
typedef TSS2_RC(* Fapi_CB_PolicyAction) (char const *objectPath, char const *action, void *userData)</code></pre><h3>Functions</h3><pre><code>TSS2_RC Fapi_SetSignCB (FAPI_CONTEXT *context, Fapi_CB_Sign callback, void *userData)
TSS2_RC Fapi_SetPolicyActionCB (FAPI_CONTEXT *context, Fapi_CB_PolicyAction callback, void *userData)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke SetSignCB.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_SetPolicyActionCB (<b>FAPI_CONTEXT</b> * context, Fapi_CB_PolicyAction callback, void * userData)</h3>
<p>Fapi_SetActionCB() registers an application-defined function as a callback that shall be called back upon encountering a policy action element.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>callback</i> The callback function for branch selection
<br/>
<i>userData</i> A pointer that is provided to all callback invocations</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if the context is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the synchronous or Async functions are called while the context has another asynchronous operation outstanding, or the Finish function is called while the context does not have an appropriate asynchronous operation outstanding.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.</p> <h3>TSS2_RC Fapi_SetSignCB (<b>FAPI_CONTEXT</b> * context, Fapi_CB_Sign callback, void * userData)</h3>
<p><b>Fapi_SetSignCB()</b> registers an application-defined function as a callback to allow the FAPI to get signatures authorizing use of TPM objects.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>callback</i> The callback function for signing selection
<br/>
<i>userData</i> A pointer that is provided to all callback invocations</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if the context is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the synchronous or Async functions are called while the context has another asynchronous operation outstanding, or the Finish function is called while the context does not have an appropriate asynchronous operation outstanding.
<br/>
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
