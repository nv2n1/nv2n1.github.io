---
title: "xtdisplaystringconversionwarning(3)"
name: "xtdisplaystringconversionwarning"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtdisplaystringconversionwarning/"
description: "XtDisplayStringConversionWarning – issue a conversion warning message"
---

<p>XtDisplayStringConversionWarning – issue a conversion warning message</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtDisplayStringConversionWarning(Display* <i>display</i>, const char *<i>from_value</i>, const char *<i>to_type</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the display connection with which the conversion is associated.</dd> 
<dt><i>from_value</i></dt> 
<dd>Specifies the string that could not be converted.</dd> 
<dt><i>to_type</i></dt> 
<dd>Specifies the target representation type requested.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtDisplayStringConversionWarning</b> function issues a warning message using <b>XtAppWarningMsg</b> with name “conversionError”, type “string”, class “XtToolkitError”, and the default message string “Cannot convert &quot;<i>from_value</i>&quot; to type <i>to_type</i>”.</p>
<p>To issue other types of warning or error messages, the type converter should use <b>XtAppWarningMsg</b> or <b>XtAppErrorMsg</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappwarningmsg/">XtAppWarningMsg</a>(3t) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
