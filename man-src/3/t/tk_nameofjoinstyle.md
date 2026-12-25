---
title: "tk_nameofjoinstyle(3)"
name: "tk_nameofjoinstyle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_nameofjoinstyle/"
description: "Tk_GetJoinStyle, Tk_NameOfJoinStyle – translate between strings and join styles"
---

<p>Tk_GetJoinStyle, Tk_NameOfJoinStyle – translate between strings and join styles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_GetJoinStyle(interp, string, joinPtr)
const char *
Tk_NameOfJoinStyle(join)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting.</dd> 
<dt>const char <i>*string</i> (in)</dt> 
<dd>String containing name of join style - one of “<b>bevel</b>”, “<b>miter</b>”, or “<b>round</b>” - or a unique abbreviation of one.</dd> 
<dt>int <i>*joinPtr</i> (out)</dt> 
<dd>Pointer to location in which to store X join style corresponding to <i>string</i>.</dd> 
<dt>int <i>join</i> (in)</dt> 
<dd>Join style: one of <b>JoinBevel</b>, <b>JoinMiter</b>, <b>JoinRound</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_GetJoinStyle</b> places in <i>*joinPtr</i> the X join style corresponding to <i>string</i>, which will be one of <b>JoinBevel</b>, <b>JoinMiter</b>, or <b>JoinRound</b>. Join styles are typically used in X graphics contexts to indicate how adjacent line segments should be joined together. See the X documentation for information on what each style implies.</p>
<p>Under normal circumstances the return value is <b>TCL_OK</b> and <i>interp</i> is unused. If <i>string</i> does not contain a valid join style or an abbreviation of one of these names, then an error message is stored in interpreter <i>interp</i>'s result, <b>TCL_ERROR</b> is returned, and <i>*joinPtr</i> is unmodified.</p>
<p><b>Tk_NameOfJoinStyle</b> is the logical inverse of <b>Tk_GetJoinStyle</b>. Given a join style such as <b>JoinBevel</b> it returns a statically-allocated string corresponding to <i>join</i>. If <i>join</i> is not a legal join style, then “unknown join style” is returned.</p> <h2>KEYWORDS</h2>
<p>bevel, join style, miter, round</p>
