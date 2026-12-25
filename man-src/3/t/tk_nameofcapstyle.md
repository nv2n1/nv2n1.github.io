---
title: "tk_nameofcapstyle(3)"
name: "tk_nameofcapstyle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_nameofcapstyle/"
description: "Tk_GetCapStyle, Tk_NameOfCapStyle – translate between strings and cap styles"
---

<p>Tk_GetCapStyle, Tk_NameOfCapStyle – translate between strings and cap styles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_GetCapStyle(interp, string, capPtr)
const char *
Tk_NameOfCapStyle(cap)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting.</dd> 
<dt>const char <i>*string</i> (in)</dt> 
<dd>String containing name of cap style - one of “<b>butt</b>”, “<b>projecting</b>”, or “<b>round</b>” - or a unique abbreviation of one.</dd> 
<dt>int <i>*capPtr</i> (out)</dt> 
<dd>Pointer to location in which to store X cap style corresponding to <i>string</i>.</dd> 
<dt>int <i>cap</i> (in)</dt> 
<dd>Cap style: one of <b>CapButt</b>, <b>CapProjecting</b>, or <b>CapRound</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_GetCapStyle</b> places in <i>*capPtr</i> the X cap style corresponding to <i>string</i>. This will be one of the values <b>CapButt</b>, <b>CapProjecting</b>, or <b>CapRound</b>. Cap styles are typically used in X graphics contexts to indicate how the end-points of lines should be capped. See the X documentation for information on what each style implies.</p>
<p>Under normal circumstances the return value is <b>TCL_OK</b> and <i>interp</i> is unused. If <i>string</i> does not contain a valid cap style or an abbreviation of one of these names, then an error message is stored in interpreter <i>interp</i>'s result, <b>TCL_ERROR</b> is returned, and <i>*capPtr</i> is unmodified.</p>
<p><b>Tk_NameOfCapStyle</b> is the logical inverse of <b>Tk_GetCapStyle</b>. Given a cap style such as <b>CapButt</b> it returns a statically-allocated string corresponding to <i>cap</i>. If <i>cap</i> is not a legal cap style, then “unknown cap style” is returned.</p> <h2>KEYWORDS</h2>
<p>butt, cap style, projecting, round</p>
