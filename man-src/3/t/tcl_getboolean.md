---
title: "tcl_getboolean(3)"
name: "tcl_getboolean"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_getboolean/"
description: "Tcl_GetInt, Tcl_GetDouble, Tcl_GetBoolean – convert from string to integer, double, or boolean"
---

<p>Tcl_GetInt, Tcl_GetDouble, Tcl_GetBoolean – convert from string to integer, double, or boolean</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_GetInt(interp, src, intPtr)
int
Tcl_GetDouble(interp, src, doublePtr)
int
Tcl_GetBoolean(interp, src, intPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting.</dd> 
<dt>const char <i>*src</i> (in)</dt> 
<dd>Textual value to be converted.</dd> 
<dt>int <i>*intPtr</i> (out)</dt> 
<dd>Points to place to store integer value converted from <i>src</i>.</dd> 
<dt>double <i>*doublePtr</i> (out)</dt> 
<dd>Points to place to store double-precision floating-point value converted from <i>src</i>.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures convert from strings to integers or double-precision floating-point values or booleans (represented as 0- or 1-valued integers). Each of the procedures takes a <i>src</i> argument, converts it to an internal form of a particular type, and stores the converted value at the location indicated by the procedure's third argument. If all goes well, each of the procedures returns <b>TCL_OK</b>. If <i>src</i> does not have the proper syntax for the desired type then <b>TCL_ERROR</b> is returned, an error message is left in the interpreter's result, and nothing is stored at *<i>intPtr</i> or *<i>doublePtr</i>.</p>
<p><b>Tcl_GetInt</b> expects <i>src</i> to consist of a collection of integer digits, optionally signed and optionally preceded and followed by white space. If the first two characters of <i>src</i> after the optional white space and sign are “<b>0x</b>” then <i>src</i> is expected to be in hexadecimal form; otherwise, if the first such characters are “<b>0o</b>” then <i>src</i> is expected to be in octal form; otherwise, if the first such characters are “<b>0b</b>” then <i>src</i> is expected to be in binary form; otherwise, if the first such character is “<b>0</b>” then <i>src</i> is expected to be in octal form; otherwise, <i>src</i> is expected to be in decimal form.</p>
<p><b>Tcl_GetDouble</b> expects <i>src</i> to consist of a floating-point number, which is: white space; a sign; a sequence of digits; a decimal point “<b>.</b>”; a sequence of digits; the letter “<b>e</b>”; a signed decimal exponent; and more white space. Any of the fields may be omitted, except that the digits either before or after the decimal point must be present and if the “<b>e</b>” is present then it must be followed by the exponent number. If there are no fields apart from the sign and initial sequence of digits (i.e., no decimal point or exponent indicator), that initial sequence of digits should take one of the forms that <b>Tcl_GetInt</b> supports, described above. The use of “<b>,</b>” as a decimal point is not supported nor should any other sort of inter-digit separator be present.</p>
<p><b>Tcl_GetBoolean</b> expects <i>src</i> to specify a boolean value. If <i>src</i> is any of <b>0</b>, <b>false</b>, <b>no</b>, or <b>off</b>, then <b>Tcl_GetBoolean</b> stores a zero value at <i>*intPtr</i>. If <i>src</i> is any of <b>1</b>, <b>true</b>, <b>yes</b>, or <b>on</b>, then 1 is stored at <i>*intPtr</i>. Any of these values may be abbreviated, and upper-case spellings are also acceptable.</p>
 <h2>KEYWORDS</h2>
<p>boolean, conversion, double, floating-point, integer</p>
