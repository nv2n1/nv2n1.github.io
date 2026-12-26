---
title: "tk_getpixelsfromobj(3)"
name: "tk_getpixelsfromobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getpixelsfromobj/"
description: "Tk_GetPixelsFromObj, Tk_GetPixels, Tk_GetMMFromObj, Tk_GetScreenMM – translate between strings and screen units"
---

<p>Tk_GetPixelsFromObj, Tk_GetPixels, Tk_GetMMFromObj, Tk_GetScreenMM – translate between strings and screen units</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_GetPixelsFromObj(interp, tkwin, objPtr, intPtr)
int
Tk_GetPixels(interp, tkwin, string, intPtr)
int
Tk_GetMMFromObj(interp, tkwin, objPtr, doublePtr)
int
Tk_GetScreenMM(interp, tkwin, string, doublePtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting.</dd> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Window whose screen geometry determines the conversion between absolute units and pixels.</dd> 
<dt>Tcl_Obj <i>*objPtr</i> (in/out)</dt> 
<dd>String value specifies a distance on the screen; internal rep will be modified to cache converted distance.</dd> 
<dt>const char <i>*string</i> (in)</dt> 
<dd>Same as <i>objPtr</i> except specification of distance is passed as a string.</dd> 
<dt>int <i>*intPtr</i> (out)</dt> 
<dd>Pointer to location in which to store converted distance in pixels.</dd> 
<dt>double <i>*doublePtr</i> (out)</dt> 
<dd>Pointer to location in which to store converted distance in millimeters.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures take as argument a specification of distance on the screen (<i>objPtr</i> or <i>string</i>) and compute the corresponding distance either in integer pixels or floating-point millimeters. In either case, <i>objPtr</i> or <i>string</i> specifies a screen distance as a floating-point number followed by one of the following characters that indicates units:</p>
<dl> 
<dt>&lt;none&gt;</dt> 
<dd>The number specifies a distance in pixels.</dd> 
<dt><b>c</b></dt> 
<dd>The number specifies a distance in centimeters on the screen.</dd> 
<dt><b>i</b></dt> 
<dd>The number specifies a distance in inches on the screen.</dd> 
<dt><b>m</b></dt> 
<dd>The number specifies a distance in millimeters on the screen.</dd> 
<dt><b>p</b></dt> 
<dd>The number specifies a distance in printer's points (1/72 inch) on the screen.</dd>
</dl>
<p><b>Tk_GetPixelsFromObj</b> converts the value of <i>objPtr</i> to the nearest even number of pixels and stores that value at <i>*intPtr</i>. It returns <b>TCL_OK</b> under normal circumstances. If an error occurs (e.g. <i>objPtr</i> contains a number followed by a character that is not one of the ones above) then <b>TCL_ERROR</b> is returned and an error message is left in <i>interp</i>'s result if <i>interp</i> is not NULL. <b>Tk_GetPixelsFromObj</b> caches information about the return value in <i>objPtr</i>, which speeds up future calls to <b>Tk_GetPixelsFromObj</b> with the same <i>objPtr</i>.</p>
<p><b>Tk_GetPixels</b> is identical to <b>Tk_GetPixelsFromObj</b> except that the screen distance is specified with a string instead of an object. This prevents <b>Tk_GetPixels</b> from caching the return value, so <b>Tk_GetPixels</b> is less efficient than <b>Tk_GetPixelsFromObj</b>.</p>
<p><b>Tk_GetMMFromObj</b> and <b>Tk_GetScreenMM</b> are similar to <b>Tk_GetPixelsFromObj</b> and <b>Tk_GetPixels</b> (respectively) except that they convert the screen distance to millimeters and store a double-precision floating-point result at <i>*doublePtr</i>.</p> <h2>KEYWORDS</h2>
<p>centimeters, convert, inches, millimeters, pixels, points, screen units</p>
