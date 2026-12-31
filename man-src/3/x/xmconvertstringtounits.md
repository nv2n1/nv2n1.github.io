---
title: "xmconvertstringtounits(3)"
name: "xmconvertstringtounits"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmconvertstringtounits/"
description: "XmConvertStringToUnits – A function that converts a string specification to a unit value \"XmConvertStringToUnits\""
---

<p><b>XmConvertStringToUnits</b> – A function that converts a string specification to a unit value &quot;XmConvertStringToUnits&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
int XmConvertStringToUnits(
Screen *screen,
String spec,
int orientation,
int to_type,
XtEnum *parse_error);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmConvertStringToUnits</b> converts a string specification value and returns the converted value as the return value from the function. This function uses the specified screen's resolution to compute the number of units for the string specification.</p>
<dl> 
<dt><i>screen</i></dt> 
<dd>Specifies the screen whose resolution is to be used for the computation.</dd> 
<dt><i>spec</i></dt> 
<dd>Specifies the string, in <i>&lt;floating value&gt;&lt;unit&gt;</i> format, to be converted.</dd> 
<dt><i>orientation</i></dt> 
<dd>Specifies whether the converter uses the horizontal or vertical screen resolution when performing the conversion. The <i>orientation</i> parameter can have values of <b>XmHORIZONTAL</b> or <b>XmVERTICAL</b>.</dd> 
<dt><i>to_type</i></dt> 
<dd>Converts the value to the unit type specified. Refer to the <b>XmNunitType</b> resource of the <b>XmGadget</b>, <b>XmManager</b>, or <b>XmPrimitive</b> reference page. This parameter can have one of the following values:</dd>
</dl> <dl> 
<dt><b>XmPIXELS</b></dt> 
<dd>The returned value will be the number of pixels.</dd> 
<dt><b>XmMILLIMETERS</b></dt> 
<dd>The returned value will be the number of millimeters.</dd> 
<dt><b>Xm100TH_MILLIMETERS</b></dt> 
<dd>The returned values will be the number of 1/100 millimeters.</dd> 
<dt><b>XmCENTIMETERS</b></dt> 
<dd>The returned values will be the number of centimeters.</dd> 
<dt><b>XmINCHES</b></dt> 
<dd>The returned values will be the number of inches.</dd> 
<dt><b>Xm1000TH_INCHES</b></dt> 
<dd>The returned values will be the number of 1/100 inches.</dd> 
<dt><b>XmPOINTS</b></dt> 
<dd>The returned values will be the number of points. A point is a text processing unit defined as 1/72 of an inch.</dd> 
<dt><b>Xm100TH_POINTS</b></dt> 
<dd>The returned values will be the number of 1/100 points.</dd> 
<dt><b>XmFONT_UNITS</b></dt> 
<dd>All values provided to the widget are treated as font units. A font unit has horizontal and vertical components. These are the values of the XmScreen resources <b>XmNhorizontalFontUnit</b> and <b>XmNverticalFontUnit</b>.</dd> 
<dt><b>Xm100TH_FONT_UNITS</b></dt> 
<dd>All values provided to the widget are treated as 1/100 of a font unit. A font unit has horizontal and vertical components. These are the values of the XmScreen resources <b>XmNhorizontalFontUnit</b> and <b>XmNverticalFontUnit</b>.</dd>
</dl> <dl> 
<dt><i>parse_error</i></dt> 
<dd>Specifies if a parsing error occurred. This is set to a value of True indicates that an error occurred, a value of False to indicate no error.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the converted value. If a NULL screen, incorrect <i>orientation</i>, or incorrect <i>unit_type</i> is supplied as parameter data, or if a parsing error occurred, 0 (zero) is returned.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmconvertunits/">XmConvertUnits</a></b>(3), <b><a href="/docs/linux/man/3-xmsetfontunits/">XmSetFontUnits</a></b>(3), and <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
