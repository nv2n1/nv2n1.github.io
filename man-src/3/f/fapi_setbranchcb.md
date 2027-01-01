---
title: "Fapi_SetBranchCB(3)"
name: "fapi_setbranchcb"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_setbranchcb/"
description: "Fapi_SetBranchCB – Fapi_SetBranchCB"
---

<p>Fapi_SetBranchCB – Fapi_SetBranchCB</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef TSS2_RC(* Fapi_CB_Branch) (char const *objectPath, char const *description, char const **branchNames, size_t numBranches, size_t *selectedBranch, void *userData)</code></pre><h3>Functions</h3><pre><code>TSS2_RC Fapi_SetBranchCB (FAPI_CONTEXT *context, Fapi_CB_Branch callback, void *userData)</code></pre><h2>Detailed Description</h2>
<p>FAPI functions to invoke SetBranchCB.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_SetBranchCB (<b>FAPI_CONTEXT</b> * context, Fapi_CB_Branch callback, void * userData)</h3>
<p>This function registers a callback that will be invoked whenever the FAPI has to decide which branch of a Policy-OR policy to use to authorize a particular FAPI operation.</p>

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
<i>TSS2_FAPI_RC_IO_ERROR</i> if the data cannot be saved.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
