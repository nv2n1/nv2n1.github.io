---
title: "m17nError(3)"
name: "m17nerror"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17nerror/"
description: "m17nError_-_Error_Hand – – Error handling of the m17n library."
---

<p>m17nError_-_Error_Hand – - Error handling of the m17n library.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum MErrorCode { MERROR_NONE, MERROR_OBJECT, MERROR_SYMBOL, MERROR_MTEXT, MERROR_TEXTPROP, MERROR_CHAR, MERROR_CHARTABLE, MERROR_CHARSET, MERROR_CODING, MERROR_RANGE, MERROR_LANGUAGE, MERROR_LOCALE, MERROR_PLIST, MERROR_MISC, MERROR_WIN, MERROR_X, MERROR_FRAME, MERROR_FACE, MERROR_DRAW, MERROR_FLT, MERROR_FONT, MERROR_FONTSET, MERROR_FONT_OTF, MERROR_FONT_X, MERROR_FONT_FT, MERROR_IM, MERROR_DB, MERROR_IO, MERROR_DEBUG, MERROR_MEMORY, MERROR_GD, MERROR_MAX } Enumeration for error code of the m17n library.</p><h3>Variables</h3><p>int merror_code External variable to hold error code of the m17n library. void(* m17n_memory_full_handler )(enum MErrorCode err) Memory allocation error handler.</p><h2>Detailed Description</h2>
<p>Error handling of the m17n library.</p>
<p>There are two types of errors that may happen in a function of the m17n library.</p>
<p>The first type is argument errors. When a library function is called with invalid arguments, it returns a value that indicates error and at the same time sets the external variable <b>merror_code</b> to a non-zero integer.</p>
<p>The second type is memory allocation errors. When the required amount of memory is not available on the system, m17n library functions call a function pointed to by the external variable m17n_memory_full_handler<b>. The default value of the variable is a pointer to the default_error_handle() function, which just calls exit()</b>.</p>
 <h2>Enumeration Type Documentation</h2> <h3>enum <b>MErrorCode</b></h3>
<p>Enumeration for error code of the m17n library. Enumeration for error code of the m17n library.</p>
<p>When a library function is called with an invalid argument, it sets the external variable <b>merror_code</b> to one of these values. All the error codes are positive integers.</p>
<p>When a memory allocation error happens, the function pointed to by the external variable <b>m17n_memory_full_handler</b> is called with one of these values as an argument.</p>

<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>MERROR_NONE </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_OBJECT </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_SYMBOL </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_MTEXT </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_TEXTPROP </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_CHAR </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_CHARTABLE </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_CHARSET </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_CODING </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_RANGE </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_LANGUAGE </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_LOCALE </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_PLIST </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_MISC </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_WIN </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_X </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_FRAME </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_FACE </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_DRAW </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_FLT </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_FONT </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_FONTSET </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_FONT_OTF </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_FONT_X </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_FONT_FT </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_IM </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_DB </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_IO </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_DEBUG </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_MEMORY </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_GD </i><b></b><i></i></dt> 
 
<dt><b></b><i>MERROR_MAX </i><b></b><i></i></dt> 

</dl> <h2>Variable Documentation</h2> <h3>int merror_code</h3>
<p>External variable to hold error code of the m17n library. The external variable <b>merror_code</b> holds an error code of the m17n library. When a library function is called with an invalid argument, it sets this variable to one of enum<b> </b><b>MErrorCode</b><b>.</b></p>
<p>This variable initially has the value 0.</p>
 <h3>void(* m17n_memory_full_handler) (enum <b>MErrorCode</b> err) (enum <b>MErrorCode</b> err)</h3>
<p>Memory allocation error handler. The external variable <b>m17n_memory_full_handler</b> holds a pointer to the function to call when a library function failed to allocate memory. <b>err</b> is one of enum<b> </b><b>MErrorCode</b><b> indicating in which function the error occurred.</b></p>
<p>This variable initially points a function that simply calls the exit <b>() function with </b><b>err</b><b> as an argument.</b></p>
<p>An application program that needs a different error handling can change this variable to point a proper function.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
