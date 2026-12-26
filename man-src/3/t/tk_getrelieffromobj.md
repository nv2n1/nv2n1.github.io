---
title: "tk_getrelieffromobj(3)"
name: "tk_getrelieffromobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getrelieffromobj/"
description: "Tk_GetReliefFromObj, Tk_GetRelief, Tk_NameOfRelief – translate between strings and relief values"
---

<p>Tk_GetReliefFromObj, Tk_GetRelief, Tk_NameOfRelief – translate between strings and relief values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_GetReliefFromObj(interp, objPtr, reliefPtr)
int
Tk_GetRelief(interp, name, reliefPtr)
const char *
Tk_NameOfRelief(relief)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in/out)</dt> 
<dd>String value contains name of relief, one of “<b>flat</b>”, “<b>groove</b>”, “<b>raised</b>”, “<b>ridge</b>”, “<b>solid</b>”, or “<b>sunken</b>” (or any unique abbreviation thereof on input); the internal rep will be modified to cache corresponding relief value.</dd> 
<dt>const char <i>*name</i> (in)</dt> 
<dd>Same as <i>objPtr</i> except description of relief is passed as a string.</dd> 
<dt>int <i>*reliefPtr</i> (out)</dt> 
<dd>Pointer to location in which to store relief value corresponding to <i>objPtr</i> or <i>name</i>.</dd> 
<dt>int <i>relief</i> (in)</dt> 
<dd>Relief value (one of <b>TK_RELIEF_FLAT</b>, <b>TK_RELIEF_RAISED</b>, <b>TK_RELIEF_SUNKEN</b>, <b>TK_RELIEF_GROOVE</b>, <b>TK_RELIEF_SOLID</b>, or <b>TK_RELIEF_RIDGE</b>).</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_GetReliefFromObj</b> places in <i>*reliefPtr</i> the relief value corresponding to the value of <i>objPtr</i>. This value will be one of <b>TK_RELIEF_FLAT</b>, <b>TK_RELIEF_RAISED</b>, <b>TK_RELIEF_SUNKEN</b>, <b>TK_RELIEF_GROOVE</b>, <b>TK_RELIEF_SOLID</b>, or <b>TK_RELIEF_RIDGE</b>. Under normal circumstances the return value is <b>TCL_OK</b> and <i>interp</i> is unused. If <i>objPtr</i> does not contain one of the valid relief names or an abbreviation of one of them, then <b>TCL_ERROR</b> is returned, <i>*reliefPtr</i> is unmodified, and an error message is stored in <i>interp</i>'s result if <i>interp</i> is not NULL. <b>Tk_GetReliefFromObj</b> caches information about the return value in <i>objPtr</i>, which speeds up future calls to <b>Tk_GetReliefFromObj</b> with the same <i>objPtr</i>.</p>
<p><b>Tk_GetRelief</b> is identical to <b>Tk_GetReliefFromObj</b> except that the description of the relief is specified with a string instead of an object. This prevents <b>Tk_GetRelief</b> from caching the return value, so <b>Tk_GetRelief</b> is less efficient than <b>Tk_GetReliefFromObj</b>.</p>
<p><b>Tk_NameOfRelief</b> is the logical inverse of <b>Tk_GetRelief</b>. Given a relief value it returns the corresponding string (<b>flat</b>, <b>raised</b>, <b>sunken</b>, <b>groove</b>, <b>solid</b>, or <b>ridge</b>). If <i>relief</i> is not a legal relief value, then “unknown relief” is returned.</p> <h2>KEYWORDS</h2>
<p>name, relief, string</p>
