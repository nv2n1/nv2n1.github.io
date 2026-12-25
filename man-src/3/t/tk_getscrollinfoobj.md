---
title: "tk_getscrollinfoobj(3)"
name: "tk_getscrollinfoobj"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getscrollinfoobj/"
description: "Tk_GetScrollInfoObj, Tk_GetScrollInfo – parse arguments for scrolling commands"
---

<p>Tk_GetScrollInfoObj, Tk_GetScrollInfo – parse arguments for scrolling commands</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_GetScrollInfoObj(interp, objc, objv, fractionPtr, stepsPtr)
int
Tk_GetScrollInfo(interp, argc, argv, fractionPtr, stepsPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting.</dd> 
<dt>int <i>objc</i> (in)</dt> 
<dd>Number of Tcl_Obj's in <i>objv</i> array.</dd> 
<dt>Tcl_Obj *const * <i>objv</i> (in)</dt> 
<dd>Argument objects. These represent the entire widget command, of which the first word is typically the widget name and the second word is typically <b>xview</b> or <b>yview</b>.</dd> 
<dt>int <i>argc</i> (in)</dt> 
<dd>Number of strings in <i>argv</i> array.</dd> 
<dt>const char ** <i>argv</i> (in)</dt> 
<dd>Argument strings. These represent the entire widget command, of which the first word is typically the widget name and the second word is typically <b>xview</b> or <b>yview</b>.</dd> 
<dt>double <i>*fractionPtr</i> (out)</dt> 
<dd>Filled in with fraction from <b>moveto</b> option, if any.</dd> 
<dt>int <i>*stepsPtr</i> (out)</dt> 
<dd>Filled in with line or page count from <b>scroll</b> option, if any. The value may be negative.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_GetScrollInfoObj</b> parses the arguments expected by widget scrolling commands such as <b>xview</b> and <b>yview</b>. It receives the entire list of words that make up a widget command and parses the words starting with <i>objv</i>[2]. The words starting with <i>objv</i>[2] must have one of the following forms:</p> <pre><b>moveto </b><i>fraction</i>
<b>scroll </b><i>number</i><b> units</b>
<b>scroll </b><i>number</i><b> pages</b></pre> <p>Any of the <b>moveto</b>, <b>scroll</b>, <b>units</b>, and <b>pages</b> keywords may be abbreviated. If <i>objv</i> has the <b>moveto</b> form, <b>TK_SCROLL_MOVETO</b> is returned as result and <i>*fractionPtr</i> is filled in with the <i>fraction</i> argument to the command, which must be a proper real value. If <i>objv</i> has the <b>scroll</b> form, <b>TK_SCROLL_UNITS</b> or <b>TK_SCROLL_PAGES</b> is returned and <i>*stepsPtr</i> is filled in with the <i>number</i> value, which must be a proper integer. If an error occurs in parsing the arguments, <b>TK_SCROLL_ERROR</b> is returned and an error message is left in interpreter <i>interp</i>'s result.</p>
<p><b>Tk_GetScrollInfo</b> is identical in function to <b>Tk_GetScrollInfoObj</b>. However, <b>Tk_GetScrollInfo</b> accepts string arguments, making it more appropriate for use with legacy widgets.</p> <h2>KEYWORDS</h2>
<p>parse, scrollbar, scrolling command, xview, yview</p>
