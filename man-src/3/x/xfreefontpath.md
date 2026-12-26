---
title: "xfreefontpath(3)"
name: "xfreefontpath"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xfreefontpath/"
description: "XSetFontPath, XGetFontPath, XFreeFontPath – set, get, or free the font search path"
---

<p>XSetFontPath, XGetFontPath, XFreeFontPath – set, get, or free the font search path</p> <h2>SYNTAX</h2>
<p>int XSetFontPath(Display *<i>display</i>, char **<i>directories</i>, int <i>ndirs</i>);</p>
<p>char **XGetFontPath(Display *<i>display</i>, int *<i>npaths_return</i>);</p>
<p>int XFreeFontPath(char **<i>list</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>directories</i></dt> 
<dd>Specifies the directory path used to look for a font. Setting the path to the empty list restores the default path defined for the X server.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>list</i></dt> 
<dd>Specifies the array of strings you want to free.</dd> 
<dt><i>ndirs</i></dt> 
<dd>Specifies the number of directories in the path.</dd> 
<dt><i>npaths_return</i></dt> 
<dd>Returns the number of strings in the font path array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetFontPath</b> function defines the directory search path for font lookup. There is only one search path per X server, not one per client. The encoding and interpretation of the strings are implementation-dependent, but typically they specify directories or font servers to be searched in the order listed. An X server is permitted to cache font information internally; for example, it might cache an entire font from a file and not check on subsequent opens of that font to see if the underlying font file has changed. However, when the font path is changed, the X server is guaranteed to flush all cached information about fonts for which there currently are no explicit resource IDs allocated. The meaning of an error from this request is implementation-dependent.</p>
<p><b>XSetFontPath</b> can generate a <b>BadValue</b> error.</p>
<p>The <b>XGetFontPath</b> function allocates and returns an array of strings containing the search path. The contents of these strings are implementation-dependent and are not intended to be interpreted by client applications. When it is no longer needed, the data in the font path should be freed by using <b>XFreeFontPath</b>.</p>
<p>The <b>XFreeFontPath</b> function frees the data allocated by <b>XGetFontPath</b>.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>XListFont</b>(3), <b>XLoadFonts</b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
