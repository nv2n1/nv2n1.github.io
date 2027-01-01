---
title: "Fapi_Free(3)"
name: "fapi_free"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fapi_free/"
description: "Fapi_Free – Fapi_Free"
---

<p>Fapi_Free – Fapi_Free</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>void Fapi_Free (void *ptr)</code></pre><h2>Detailed Description</h2>
<p>FAPI function to invoke Free.</p> <h2>Function Documentation</h2> <h3>void Fapi_Free (void * ptr)</h3>
<p>Frees a FAPI allocated return buffer.</p>

<p>Fapi_Free is a helper function that is a wrapper around free(). This allows programs that are built using a different version of the C runtime to free memory that has been allocated by the esys library on Windows.</p>

<p><b>Parameters</b></p>
<p><i>ptr</i> A pointer to the object that is to be freed.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for tpm2-tss from the source code.</p>
