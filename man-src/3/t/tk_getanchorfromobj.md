---
title: "tk_getanchorfromobj(3)"
name: "tk_getanchorfromobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getanchorfromobj/"
description: "Tk_GetAnchorFromObj, Tk_GetAnchor, Tk_NameOfAnchor – translate between strings and anchor positions"
---

<p>Tk_GetAnchorFromObj, Tk_GetAnchor, Tk_NameOfAnchor – translate between strings and anchor positions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_GetAnchorFromObj(interp, objPtr, anchorPtr)
int
Tk_GetAnchor(interp, string, anchorPtr)
const char *
Tk_NameOfAnchor(anchor)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting, or NULL.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in/out)</dt> 
<dd>String value contains name of anchor point: “<b>n</b>”, “<b>ne</b>”, “<b>e</b>”, “<b>se</b>”, “<b>s</b>”, “<b>sw</b>”, “<b>w</b>”, “<b>nw</b>”, or “<b>center</b>”; internal rep will be modified to cache corresponding Tk_Anchor. In the case of “<b>center</b>” on input, a non-empty abbreviation of it may also be used on input.</dd> 
<dt>const char <i>*string</i> (in)</dt> 
<dd>Same as <i>objPtr</i> except description of anchor point is passed as a string.</dd> 
<dt>int <i>*anchorPtr</i> (out)</dt> 
<dd>Pointer to location in which to store anchor position corresponding to <i>objPtr</i> or <i>string</i>.</dd> 
<dt>Tk_Anchor <i>anchor</i> (in)</dt> 
<dd>Anchor position, e.g. <b>TCL_ANCHOR_CENTER</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_GetAnchorFromObj</b> places in <i>*anchorPtr</i> an anchor position (enumerated type <b>Tk_Anchor</b>) corresponding to <i>objPtr</i>'s value. The result will be one of <b>TK_ANCHOR_N</b>, <b>TK_ANCHOR_NE</b>, <b>TK_ANCHOR_E</b>, <b>TK_ANCHOR_SE</b>, <b>TK_ANCHOR_S</b>, <b>TK_ANCHOR_SW</b>, <b>TK_ANCHOR_W</b>, <b>TK_ANCHOR_NW</b>, or <b>TK_ANCHOR_CENTER</b>. Anchor positions are typically used for indicating a point on an object that will be used to position the object, e.g. <b>TK_ANCHOR_N</b> means position the top center point of the object at a particular place.</p>
<p>Under normal circumstances the return value is <b>TCL_OK</b> and <i>interp</i> is unused. If <i>string</i> does not contain a valid anchor position or an abbreviation of one of these names, <b>TCL_ERROR</b> is returned, <i>*anchorPtr</i> is unmodified, and an error message is stored in <i>interp</i>'s result if <i>interp</i> is not NULL. <b>Tk_GetAnchorFromObj</b> caches information about the return value in <i>objPtr</i>, which speeds up future calls to <b>Tk_GetAnchorFromObj</b> with the same <i>objPtr</i>.</p>
<p><b>Tk_GetAnchor</b> is identical to <b>Tk_GetAnchorFromObj</b> except that the description of the anchor is specified with a string instead of an object. This prevents <b>Tk_GetAnchor</b> from caching the return value, so <b>Tk_GetAnchor</b> is less efficient than <b>Tk_GetAnchorFromObj</b>.</p>
<p><b>Tk_NameOfAnchor</b> is the logical inverse of <b>Tk_GetAnchor</b>. Given an anchor position such as <b>TK_ANCHOR_N</b> it returns a statically-allocated string corresponding to <i>anchor</i>. If <i>anchor</i> is not a legal anchor value, then “unknown anchor position” is returned.</p> <h2>KEYWORDS</h2>
<p>anchor position</p>
