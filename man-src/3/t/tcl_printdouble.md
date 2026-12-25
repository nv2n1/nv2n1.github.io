---
title: "tcl_printdouble(3)"
name: "tcl_printdouble"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_printdouble/"
description: "Tcl_PrintDouble – Convert floating value to string"
---

<p>Tcl_PrintDouble – Convert floating value to string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_PrintDouble(interp, value, dst)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Before Tcl 8.0, the <b>tcl_precision</b> variable in this interpreter controlled the conversion. As of Tcl 8.0, this argument is ignored and the conversion is controlled by the <b>tcl_precision</b> variable that is now shared by all interpreters.</dd> 
<dt>double <i>value</i> (in)</dt> 
<dd>Floating-point value to be converted.</dd> 
<dt>char <i>*dst</i> (out)</dt> 
<dd>Where to store the string representing <i>value</i>. Must have at least <b>TCL_DOUBLE_SPACE</b> characters of storage.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_PrintDouble</b> generates a string that represents the value of <i>value</i> and stores it in memory at the location given by <i>dst</i>. It uses <b>%g</b> format to generate the string, with one special twist: the string is guaranteed to contain either a “.” or an “e” so that it does not look like an integer. Where <b>%g</b> would generate an integer with no decimal point, <b>Tcl_PrintDouble</b> adds “.0”.</p>
<p>If the <b>tcl_precision</b> value is non-zero, the result will have precisely that many digits of significance. If the value is zero (the default), the result will have the fewest digits needed to represent the number in such a way that <b>Tcl_NewDoubleObj</b> will generate the same number when presented with the given string. IEEE semantics of rounding to even apply to the conversion.</p> <h2>KEYWORDS</h2>
<p>conversion, double-precision, floating-point, string</p>
