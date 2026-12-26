---
title: "tk_getdash(3)"
name: "tk_getdash"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_getdash/"
description: "Tk_GetDash – convert from string to valid dash structure."
---

<p>Tk_GetDash – convert from string to valid dash structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_GetDash(interp, string, dashPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter to use for error reporting.</dd> 
<dt>const char <i>*string</i> (in)</dt> 
<dd>Textual value to be converted.</dd> 
<dt>Tk_Dash <i>*dashPtr</i> (out)</dt> 
<dd>Points to place to store the dash pattern value converted from <i>string</i>. Must not be NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedure parses the string and fills in the result in the Tk_Dash structure. The string can be a list of integers or a character string containing only “<b>.,-_</b>” and spaces. If all goes well, <b>TCL_OK</b> is returned and a dash descriptor is stored in the variable pointed to by <i>dashPtr</i>. If <i>string</i> does not have the proper syntax then <b>TCL_ERROR</b> is returned, an error message is left in the interpreter's result, and nothing is stored at *<i>dashPtr</i>.</p>
<p>The first possible syntax is a list of integers. Each element represents the number of pixels of a line segment. Only the odd segments are drawn using the “outline” color. The other segments are drawn transparent.</p>
<p>The second possible syntax is a character list containing only 5 possible characters “<b>.,-_ </b>”. The space can be used to enlarge the space between other line elements, and can not occur in the first position of the string. Some examples:</p>
 <pre>    -dash .     = -dash {2 4}
    -dash -     = -dash {6 4}
    -dash -.    = -dash {6 4 2 4}
    -dash -..   = -dash {6 4 2 4 2 4}
    -dash {. }  = -dash {2 8}
    -dash ,     = -dash {4 4}</pre> <p>The main difference between this syntax and the numeric is that it is shape-conserving. This means that all values in the dash list will be multiplied by the line width before display. This ensures that “.” will always be displayed as a dot and “-” always as a dash regardless of the line width.</p>
<p>On systems where only a limited set of dash patterns, the dash pattern will be displayed as the most close dash pattern that is available. For example, on Windows only the first 4 of the above examples are available; the last 2 examples will be displayed identically to the first one.</p> <h2>SEE ALSO</h2>
<p>canvas(3tk), <a href="/docs/linux/man/3-tk_createitemtype/">Tk_CreateItemType</a>(3tk)</p> <h2>KEYWORDS</h2>
<p>dash, conversion</p>
