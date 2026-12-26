---
title: "tk_getjustifyfromobj(3)"
name: "tk_getjustifyfromobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getjustifyfromobj/"
description: "Tk_GetJustifyFromObj, Tk_GetJustify, Tk_NameOfJustify – translate between strings and justification styles"
---

<p>Tk_GetJustifyFromObj, Tk_GetJustify, Tk_NameOfJustify – translate between strings and justification styles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_GetJustifyFromObj(interp, objPtr, justifyPtr)
int
Tk_GetJustify(interp, string, justifyPtr)
const char *
Tk_NameOfJustify(justify)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting, or NULL.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in/out)</dt> 
<dd>String value contains name of justification style - one of “<b>left</b>”, “<b>right</b>”, or “<b>center</b>” - or a unique abbreviation of one. The internal rep will be modified to cache corresponding justify value.</dd> 
<dt>const char <i>*string</i> (in)</dt> 
<dd>Same as <i>objPtr</i> except description of justification style is passed as a string.</dd> 
<dt>int <i>*justifyPtr</i> (out)</dt> 
<dd>Pointer to location in which to store justify value corresponding to <i>objPtr</i> or <i>string</i>.</dd> 
<dt>Tk_Justify <i>justify</i> (in)</dt> 
<dd>Justification style (one of the values listed below).</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_GetJustifyFromObj</b> places in <i>*justifyPtr</i> the justify value corresponding to <i>objPtr</i>'s value. This value will be one of the following:</p>
<dl> 
<dt><b>TK_JUSTIFY_LEFT</b></dt> 
<dd>Means that the text on each line should start at the left edge of the line; as a result, the right edges of lines may be ragged.</dd> 
<dt><b>TK_JUSTIFY_RIGHT</b></dt> 
<dd>Means that the text on each line should end at the right edge of the line; as a result, the left edges of lines may be ragged.</dd> 
<dt><b>TK_JUSTIFY_CENTER</b></dt> 
<dd>Means that the text on each line should be centered; as a result, both the left and right edges of lines may be ragged.</dd>
</dl>
<p>Under normal circumstances the return value is <b>TCL_OK</b> and <i>interp</i> is unused. If <i>objPtr</i> does not contain a valid justification style or an abbreviation of one of these names, <b>TCL_ERROR</b> is returned, <i>*justifyPtr</i> is unmodified, and an error message is stored in <i>interp</i>'s result if <i>interp</i> is not NULL. <b>Tk_GetJustifyFromObj</b> caches information about the return value in <i>objPtr</i>, which speeds up future calls to <b>Tk_GetJustifyFromObj</b> with the same <i>objPtr</i>.</p>
<p><b>Tk_GetJustify</b> is identical to <b>Tk_GetJustifyFromObj</b> except that the description of the justification is specified with a string instead of an object. This prevents <b>Tk_GetJustify</b> from caching the return value, so <b>Tk_GetJustify</b> is less efficient than <b>Tk_GetJustifyFromObj</b>.</p>
<p><b>Tk_NameOfJustify</b> is the logical inverse of <b>Tk_GetJustify</b>. Given a justify value it returns a statically-allocated string corresponding to <i>justify</i>. If <i>justify</i> is not a legal justify value, then “unknown justification style” is returned.</p> <h2>KEYWORDS</h2>
<p>center, fill, justification, string</p>
