---
title: "mstl_convertsamples(3)"
name: "mstl_convertsamples"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mstl_convertsamples/"
description: "mst_convertsamples – Convert data samples between numeric types"
---

<p>mst_convertsamples – Convert data samples between numeric types</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int  mst_convertsamples ( MSTrace *mst, char type, flag truncate);
int  mstl_convertsamples ( MSTraceSeg *seg, char type, flag truncate);</code></pre><h2>DESCRIPTION</h2>
<p><b>mst_convertsamples</b> and <b>mst_convertsamples</b> convert any data samples associated with an <i>MSTrace</i> or <i>MSTraceSeg</i> to a specified type<i>.</i></p>
<p>The routines can convert between 32-bit integers (type <i>i</i>), 32-bit floats (type <i>f</i>) and 64-bit doubles (type <i>d</i>).</p>
<p>When converting float and double sample types to integer type a simple rounding is applied by adding 0.5 to the sample value before converting (truncating) to integer. This compensates for common machine representations of floating point values (e.g. &quot;40.0&quot; represented by &quot;39.99999999&quot;).</p>
<p>If the <i>truncate</i> flag is true data samples will be truncated to integers even if loss of sample precision is detected. If the <i>truncate</i> flag is false (0) and loss of precision is detected an error is returned. Loss of precision is determined by testing that the difference between the floating point value and the (truncated) integer value is greater than 0.000001.</p>
<p>ASCII data samples (type <i>a</i>) cannot be converted, if supplied or requested an error will be returned.</p>
 <h2>RETURN VALUES</h2>
<p><b>mst_convertsamples</b> and <b>mstl_convertsamples</b> return 0 on success and -1 on error.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
