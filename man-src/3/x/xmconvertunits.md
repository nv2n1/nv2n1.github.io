---
title: "xmconvertunits(3)"
name: "xmconvertunits"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmconvertunits/"
description: "XmConvertUnits – A function that converts a value in one unit type to another unit type \"XmConvertUnits\""
---

<p><b>XmConvertUnits</b> – A function that converts a value in one unit type to another unit type &quot;XmConvertUnits&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
int XmConvertUnits(
Widget widget,
int orientation,
int from_unit_type,
int from_value,
int to_unit_type);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmConvertUnits</b> converts the value and returns it as the return value from the function. For resources of type, dimension, or position, you can specify units using the syntax described in the <b>XmNunitType</b> resource of the <b>XmPrimitive</b> reference page.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget for which the data is to be converted.</dd> 
<dt><i>orientation</i></dt> 
<dd>Specifies whether the converter uses the horizontal or vertical screen resolution when performing the conversions. The <i>orientation</i> parameter can have values of <b>XmHORIZONTAL</b> or <b>XmVERTICAL</b>.</dd> 
<dt><i>from_unit_type</i></dt> 
<dd>Specifies the current unit type of the supplied value</dd> 
<dt><i>from_value</i></dt> 
<dd>Specifies the value to be converted</dd> 
<dt><i>to_unit_type</i></dt> 
<dd>Converts the value to the unit type specified</dd>
</dl>
<p>The parameters <i>from_unit_type</i> and <i>to_unit_type</i> can have the following values:</p>
<dl> 
<dt><b>XmPIXELS</b></dt> 
<dd>All values provided to the widget are treated as pixel values. This is the default for the resource.</dd> 
<dt><b>XmMILLIMETERS</b></dt> 
<dd>All values provided to the widget are treated as millimeter values.</dd> 
<dt><b>Xm100TH_MILLIMETERS</b></dt> 
<dd>All values provided to the widget are treated as 1/100 of a millimeter.</dd> 
<dt><b>XmCENTIMETERS</b></dt> 
<dd>All values provided to the widget are treated as centimeter values.</dd> 
<dt><b>XmINCHES</b></dt> 
<dd>All values provided to the widget are treated as inch values.</dd> 
<dt><b>Xm1000TH_INCHES</b></dt> 
<dd>All values provided to the widget are treated as 1/1000 of an inch.</dd> 
<dt><b>XmPOINTS</b></dt> 
<dd>All values provided to the widget are treated as point values. A point is a unit used in text processing applications and is defined as 1/72 of an inch.</dd> 
<dt><b>Xm100TH_POINTS</b></dt> 
<dd>All values provided to the widget are treated as 1/100 of a point. A point is a unit typically used in text processing applications and is defined as 1/72 of an inch.</dd> 
<dt><b>XmFONT_UNITS</b></dt> 
<dd>All values provided to the widget are treated as normal font units. A font unit has horizontal and vertical components. These are the values of the XmScreen resources <b>XmNhorizontalFontUnit</b> and <b>XmNverticalFontUnit</b>.</dd> 
<dt><b>Xm100TH_FONT_UNITS</b></dt> 
<dd>All values provided to the widget are treated as 1/100 of a font unit. A font unit has horizontal and vertical components. These are the values of the XmScreen resources <b>XmNhorizontalFontUnit</b> and <b>XmNverticalFontUnit</b>.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the converted value. If a NULL widget, incorrect <i>orientation</i>, or incorrect <i>unit_type</i> is supplied as parameter data, 0 (zero) is returned.</p> <h2>RELATED</h2>
<p><b>XmPrimitive</b>, <b><a href="/docs/linux/man/3-xmsetfontunits/">XmSetFontUnits</a></b>(3), and <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
