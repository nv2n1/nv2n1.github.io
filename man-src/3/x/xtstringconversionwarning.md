---
title: "xtstringconversionwarning(3)"
name: "xtstringconversionwarning"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtstringconversionwarning/"
description: "XtStringConversionWarning – issue a conversion warning message"
---

<p>XtStringConversionWarning – issue a conversion warning message</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtStringConversionWarning(const char *<i>src</i>, const char *<i>dst_type</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>Specifies the string that could not be converted.</dd> 
<dt><i>dst_type</i></dt> 
<dd>Specifies the name of the type to which the string could not be converted.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtStringConversionWarning</b> function issues a warning message with name “conversionError”, type “string”, class “XtToolkitError”, and the default message string “Cannot convert &quot;<i>src</i>&quot; to type <i>dst_type</i>”.</p>
<p><b>XtStringConversionWarning</b> has been replaced by <b>XtDisplayStringConversionWarning</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappaddconverter/">XtAppAddConverter</a>(3), <a href="/docs/linux/man/3-xtapperrormsg/">XtAppErrorMsg</a>(3t), <a href="/docs/linux/man/3-xtconvert/">XtConvert</a>(3), <a href="/docs/linux/man/3-xtdisplaystringconversionwarning/">XtDisplayStringConversionWarning</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
