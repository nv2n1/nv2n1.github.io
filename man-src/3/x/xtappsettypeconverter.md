---
title: "xtappsettypeconverter(3)"
name: "xtappsettypeconverter"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtappsettypeconverter/"
description: "XtAppSetTypeConverter, XtSetTypeConverter – register resource converter"
---

<p>XtAppSetTypeConverter, XtSetTypeConverter – register resource converter</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtAppSetTypeConverter(XtAppContext <i>app_context</i>, const char *<i>from_type</i>, const char * <i>to_type</i>, XtTypeConverter <i>converter</i>, XtConvertArgList <i>convert_args</i>, Cardinal <i>num_args</i>, XtCacheType <i>cache_type</i>, XtDestructor <i>destructor</i>);</p>
<p>void XtSetTypeConverter(const char *<i>from_type</i>, const char *<i>to_type</i>, XtTypeConverter <i>converter</i>, XtConvertArgList <i>convert_args</i>, Cardinal <i>num_args</i>, XtCacheType <i>cache_type</i>, XtDestructor <i>destructor</i>);</p> <h2>ARGUMENTS</h2>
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
<dt><i>cache_type</i></dt> 
<dd>Specifies whether or not resources produced by this converter are sharable or display-specific and when they should be freed.</dd> 
<dt><i>destructor</i></dt> 
<dd>Specifies a destroy procedure for resources produced by this conversion, or NULL if no additional action is required to deallocate resources produced by the converter.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtSetTypeConverter</b> registers the specified type converter and destructor in all application contexts created by the calling process, including any future application contexts that may be created. <b>XtAppSetTypeConverter</b> registers the specified type converter in the single application context specified. If the same <i>from_type</i> and <i>to_type</i> are specified in multiple calls to either function, the most recent overrides the previous ones.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
