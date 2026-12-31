---
title: "mat_vargetstructfieldnames(3)"
name: "mat_vargetstructfieldnames"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_vargetstructfieldnames/"
description: "Mat_VarGetStructFieldnames – Get the fieldnames of a structure variable."
---

<p><code>Mat_VarGetStructFieldnames</code> – Get the fieldnames of a structure variable.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
char * const *
Mat_VarGetStructFieldnames(const matvar_t *matvar);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarGetStructFieldnames</code>() function returns the fieldnames of the structure variable <var>matvar.</var></p> <h2>RETURN VALUES</h2>
<p>An array of fieldnames is returned of the variable is a valid structure variable. Otherwise NULL is returned. The <code>Mat_VarGetNumberOfFields</code>() function returns the number of fields for the structure.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_vargetnumberoffields/">Mat_VarGetNumberOfFields</a>(3)</p>
