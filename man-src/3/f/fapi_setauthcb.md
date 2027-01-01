---
title: "Fapi_SetAuthCB(3)"
name: "fapi_setauthcb"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_setauthcb/"
description: "Fapi_SetAuthCB – Fapi_SetAuthCB"
---

<p>Fapi_SetAuthCB – Fapi_SetAuthCB</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef TSS2_RC(* Fapi_CB_Auth) (char const *objectPath, char const *description, char const **auth, void *userData)</code></pre><h3>Functions</h3><pre><code>TSS2_RC Fapi_SetAuthCB (FAPI_CONTEXT *context, Fapi_CB_Auth callback, void *userData)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke SetAuthCB.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_SetAuthCB (<b>FAPI_CONTEXT</b> * context, Fapi_CB_Auth callback, void * userData)</h3>
<p>This function registers an application-defined function as a callback to allow the TSS to get authorization values from the application.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>callback</i> The callback function for auth value retrieval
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
