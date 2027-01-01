---
title: "Fapi_GetPollHandles(3)"
name: "fapi_getpollhandles"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_getpollhandles/"
description: "Fapi_GetPollHandles – Fapi_GetPollHandles"
---

<p>Fapi_GetPollHandles – Fapi_GetPollHandles</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_GetPollHandles (FAPI_CONTEXT *context, FAPI_POLL_HANDLE **handles, size_t *num_handles)</code></pre><h2>Detailed Description</h2>
<p>FAPI function to retrieve the poll handles currently used by the corresponding <b>FAPI_CONTEXT</b>.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_GetPollHandles (<b>FAPI_CONTEXT</b> * context, FAPI_POLL_HANDLE ** handles, size_t * num_handles)</h3>
<p>Retrieve handles for polling</p>

<p>Returns an array of handles that can be polled on to get notified when data from the TPM or from a disk operation is available.</p>

<p>The corresponding code should look similar to follows: do { r = Fapi_GetPollHandles(fc, &amp;ph, &amp;nph); if (r == TSS2_RC_SUCCESS) { poll(ph, nph, -1); Fapi_Free(ph); } r = Fapi_*_Finish(fc, ...); } while (r == TSS2_FAPI_RC_TRY_AGAIN);</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>handles</i> An array of poll handle entries
<br/>
<i>num_handles</i> The size of the array in handles</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context or data is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_BAD_SEQUENCE</i> if the context has no asynchronous operation pending.
<br/>
<i>TSS2_FAPI_RC_NO_HANDLE</i> if there are no handles to poll on
<br/>
<i>TSS2_FAPI_RC_MEMORY</i> if the FAPI cannot allocate enough memory for internal operations or return parameters.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
