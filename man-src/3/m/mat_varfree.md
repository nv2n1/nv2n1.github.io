---
title: "mat_varfree(3)"
name: "mat_varfree"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_varfree/"
description: "Mat_VarFree – Frees a MAT variable structure."
---

<p><code>Mat_VarFree</code> – Frees a MAT variable structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
void
Mat_VarFree(matvar_t *matvar);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarFree</code>() function free's the memory used by a MAT variable structure. If the variable was not created with the <code>MAT_F_DONT_COPY_DATA</code> flag, the variable data is also free'd.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_varcreate/">Mat_VarCreate</a>(3), <a href="/docs/linux/man/3-mat_varcreatestruct/">Mat_VarCreateStruct</a>(3)</p>
