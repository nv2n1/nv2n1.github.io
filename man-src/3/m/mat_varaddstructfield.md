---
title: "mat_varaddstructfield(3)"
name: "mat_varaddstructfield"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_varaddstructfield/"
description: "Mat_VarAddStructField – Adds a field to a structure array."
---

<p><code>Mat_VarAddStructField</code> – Adds a field to a structure array.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
int
Mat_VarAddStructField(matvar_t *matvar, const char *fieldname);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarAddStructField</code>() function adds a fieldname to the structure variable <var>matvar.</var></p> <h2>RETURN VALUES</h2>
<p>0 is returned on success.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_varcreatestruct/">Mat_VarCreateStruct</a>(3)</p>
