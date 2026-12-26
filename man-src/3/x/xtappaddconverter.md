---
title: "xtappaddconverter(3)"
name: "xtappaddconverter"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtappaddconverter/"
description: "XtAppAddConverter, XtAddConverter – register resource converter"
---

<p>XtAppAddConverter, XtAddConverter – register resource converter</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtAppAddConverter(XtAppContext <i>app_context</i>, const char *<i>from_type</i>, const char *<i>to_type</i>, XtConverter <i>converter</i>, XtConvertArgList <i>convert_args</i>, Cardinal <i>num_args</i>);</p>
<p>void XtAddConverter(const char *<i>from_type</i>, const char *<i>to_type</i>, XtConverter <i>converter</i>, XtConvertArgList <i>convert_args</i>, Cardinal <i>num_args</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd> 
<dt><i>converter</i></dt> 
<dd>Specifies the type converter procedure.</dd> 
<dt><i>convert_args</i></dt> 
<dd>Specifies how to compute the additional arguments to the converter or NULL.</dd> 
<dt><i>from_type</i></dt> 
<dd>Specifies the source type.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the number of additional arguments to the converter or zero.</dd> 
<dt><i>to_type</i></dt> 
<dd>Specifies the destination type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtAppAddConverter</b> is equivalent in function to <b>XtAppSetTypeConverter</b> with <i>cache_type</i> equal to <b>XtCacheAll</b> for old-format type converters. It has been superseded by <b>XtAppSetTypeConverter</b>.</p>
<p><b>XtAddConverter</b> is equivalent in function to <b>XtSetTypeConverter</b> with <i>cache_type</i> equal to <b>XtCacheAll</b> for old-format type converters. It has been superseded by <b>XtSetTypeConverter</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtconvert/">XtConvert</a>(3), <a href="/docs/linux/man/3-xtstringconversionwarning/">XtStringConversionWarning</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
