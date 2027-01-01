---
title: "Fapi_GetTcti(3)"
name: "fapi_gettcti"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_gettcti/"
description: "Fapi_GetTcti – Fapi_GetTcti"
---

<p>Fapi_GetTcti – Fapi_GetTcti</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>TSS2_RC Fapi_GetTcti (FAPI_CONTEXT *context, TSS2_TCTI_CONTEXT **tcti)</code></pre><h2>Detailed Description</h2>
<p>FAPI function to retrieve the TSS2_TCTI_CONTEXT currently used by the corresponding <b>FAPI_CONTEXT</b>.</p> <h2>Function Documentation</h2> <h3>TSS2_RC Fapi_GetTcti (<b>FAPI_CONTEXT</b> * context, TSS2_TCTI_CONTEXT ** tcti)</h3>
<p>One-Call function for Fapi_GetTcti</p>

<p>Fapi_GetTcti returns the TSS2_TCTI_CONTEXT currently used by the provided <b>FAPI_CONTEXT</b>. The purpose is to enable advanced access to the TPM that is currently being talked to. It is especially useful in combination with <b>Fapi_GetTpmBlobs()</b>.</p>

<p>Note: The application must ensure that this TSS2_TCTI_CONTEXT is not being used in parallel to the processing of a FAPI command.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b>
<br/>
<i>tcti</i> The TSS2_TCTI_CONTEXT used to talk to the current TPM.</p>
<p><b>Return values</b></p>
<p><i>TSS2_RC_SUCCESS</i> if the function call was a success.
<br/>
<i>TSS2_FAPI_RC_BAD_REFERENCE</i> if context, tcti is NULL.
<br/>
<i>TSS2_FAPI_RC_BAD_CONTEXT</i> if context corruption is detected.
<br/>
<i>TSS2_FAPI_RC_NO_TPM</i> if FAPI was started in non-TPM mode.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
