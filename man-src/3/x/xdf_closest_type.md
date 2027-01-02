---
title: "xdf_closest_type(3)"
name: "xdf_closest_type"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_closest_type/"
description: "xdf_closest_type – Returns a compatible data type"
---

<p>xdf_closest_type – Returns a compatible data type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
int xdf_closest_type(struct xdf* xdf, enum xdftype target);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_closest_type</b>() selects among the data types supported by the file referenced by <i>xdf</i> the type that is the closest to the <i>target</i> argument. The selected type can then be safely used in a call to <b>xdf_set_chconf</b>(3) with the <b>XDF_CF_STOTYPE</b> field.</p>
<p>The selection algorithm is based on the 3 following criterions (cited by priority, i.e. most important cited first): data size, signed/unsigned type, float/integer value. The data size criterion forces the selected type to have a data size (number of byte to represent the value) equal or bigger than the one of the target type (with a preference with sizes the closest to the size of <i>target</i>). The signed/unsigned criterion tries to select a type that has the same signeness (signed or unsigned data type) as the target. Finally the float/integer criterion tries to select a floating point type if <i>target</i> is float or double or an integer data type if <i>target</i> is an integer type.</p>
<p>As a consequence, if <i>target</i> is supported by the underlying file format of <i>xdf</i>, the function is ensured to return <i>target</i>.</p> <h2>RETURN VALUE</h2>
<p><b>xdf_closest_type</b>() returns the selected data type in case of success, otherwise -1 and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>the <i>xdf</i> pointer is <b>NULL</b>, or the argument <i>type</i> is not an admissible <b>enum xdftype</b> value.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xdf_set_chconf</b>(3)</p>
