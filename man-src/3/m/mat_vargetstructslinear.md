---
title: "mat_vargetstructslinear(3)"
name: "mat_vargetstructslinear"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mat_vargetstructslinear/"
description: "Mat_VarGetStructsLinear – Linearly index a structure variable"
---

<p><code>Mat_VarGetStructsLinear</code> – Linearly index a structure variable</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;matio.h&gt;
matvar_t *
Mat_VarGetStructsLinear(const matvar_t *matvar, int start, int stride, int edge, int copy_fields);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>Mat_VarGetStructsLinear</code>() function selects a subarray from a structure array <var>matvar.</var> Each of the elements in the subarray contains all of the fields of the structure. The indexing starts at the <var>start</var> element in the array (0 being the first element), and reads every <var>stride</var> values (1 being every element, 2 every other element, etc.). The total number of elements in the subarray is specified as <var>edge.</var> The original array must have at least <var>start+(stride-1)*edge+1</var> elements. The <var>copy_fields</var> option specifies whether the fields of the original structure are copied for the new subarray. If set to 0, the returned structure array's fields have the same pointer as the original array, and the <code>data</code> field of the subarray structure. The subarray is marked with the conserve memory flag indicating that the fields should not be free'd. They are free'd when the original structure is free'd.</p> <h2>RETURN VALUES</h2>
<p>A subarray of the original structure array, or NULL if there is an error.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mat_vargetstructs/">Mat_VarGetStructs</a>(3)</p>
