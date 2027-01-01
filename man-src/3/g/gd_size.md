---
title: "GD_SIZE(3)"
name: "gd_size"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_size/"
description: "GD_SIZE – report the size of a GetData data sample"
---

<p>GD_SIZE – report the size of a GetData data sample</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int GD_SIZE(gd_type_t type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>GD_SIZE</b>() preprocessor macro returns the size in bytes of a single sample of data of the type specified by <i>type</i>, which should be one of the symbols:</p>
<dl> 
 
<dd><b>GD_NULL</b>, <b>GD_UINT8</b>, <b>GD_INT8</b>, <b>GD_UINT16</b>, <b>GD_INT16</b>, <b>GD_UINT32</b>, <b>GD_INT32</b>, <b>GD_FLOAT32</b>, <b>GD_FLOAT64</b>, <b>GD_COMPLEX64</b>, <b>GD_COMPLEX128</b>, <b>GD_STRING</b>, <b>GD_UNKNOWN</b>.</dd>
</dl>
<p>Passing <b>GD_NULL</b> or <b>GD_UNKNOWN</b> to this macro will return zero. Passing <b>GD_STRING</b> will return <b>sizeof(const char*)</b>. For the other types, the value returned is simply the bit-size encoded in the type symbol divided by eight, so, e.g., <b>GD_SIZE(GD_COMPLEX64)</b> will return 8.</p>
<p>No error checking is performed on <i>type</i>: behaviour resulting from passing something other than the symbols listed above to this macro is unspecified. See <b>gd_getdata</b>(3) for the meaning of the above symbols.</p>
 <h2>HISTORY</h2>
<p>The <b>GD_SIZE</b>() macro appeared in GetData-0.3.0</p>
 <h2>SEE ALSO</h2>
<p><b>gd_getdata</b>(3)</p>
