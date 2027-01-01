---
title: "Fapi_Finalize(3)"
name: "fapi_finalize"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_finalize/"
description: "Fapi_Finalize – Fapi_Finalize"
---

<p>Fapi_Finalize – Fapi_Finalize</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>void Fapi_Finalize (FAPI_CONTEXT **context)</code></pre><h2>Detailed Description</h2>
<p>FAPI function to invoke Finalize.</p> <h2>Function Documentation</h2> <h3>void Fapi_Finalize (<b>FAPI_CONTEXT</b> ** context)</h3>
<p>One-Call function for Fapi_Finalize</p>

<p><b>Fapi_Finalize()</b> finalizes a context by closing IPC/RPC connections and freeing its consumed memory.</p>

<p><b>Parameters</b></p>
<p><i>context</i> The <b>FAPI_CONTEXT</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
