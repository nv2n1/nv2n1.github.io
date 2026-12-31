---
title: "mat_vargetnumberoffields(3)"
name: "mat_vargetnumberoffields"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_vargetnumberoffields/"
description: "Mat_VarGetNumberOfFields – Gets the number of fields for a structure variable."
---

<p><code>Mat_VarGetNumberOfFields</code> – Gets the number of fields for a structure variable.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
unsigned
Mat_VarGetNumberOfFields(const matvar_t *matvar);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarGetNumberOfFields</code>() function returns the number of fields for the structure variable <var>matvar.</var></p> <h2>RETURN VALUES</h2>
<p>The number of fields will be returned on success, and 0 otherwise. Note also that a structure can validly contain 0 fields.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_vargetstructfieldnames/">Mat_VarGetStructFieldnames</a>(3)</p>
