---
title: "xmcvtstringtounittype(3)"
name: "xmcvtstringtounittype"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcvtstringtounittype/"
description: "XmCvtStringToUnitType – A function that converts a string to a unit-type value \"XmCvtStringToUnitType\""
---

<p><b>XmCvtStringToUnitType</b> – A function that converts a string to a unit-type value &quot;XmCvtStringToUnitType&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmCvtStringToUnitType(
XrmValuePtr args,
Cardinal * num_args,
XrmValue * from_val,
XrmValue * to_val);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCvtStringToUnitType</b> converts a string to a unit type. Refer to the reference pages for <b>XmGadget</b>, <b>XmManager</b>, or <b>XmPrimitive</b> for a description of the valid unit types. Use of this function as a resource converter is obsolete. It has been replaced by a new resource converter that uses the RepType facility.</p>
<dl> 
<dt><i>args</i></dt> 
<dd>Specifies a list of additional <b>XrmValue</b> arguments to the converter if additional context is needed to perform the conversion. For example, the string-to-font converter needs the widget's screen and the string-to-pixel converter needs the widget's screen and color map. This argument is often NULL.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the number of additional <b>XrmValue</b> arguments. This argument is often zero.</dd> 
<dt><i>from_val</i></dt> 
<dd>Specifies the value to convert</dd> 
<dt><i>to_val</i></dt> 
<dd>Specifies the descriptor to use to return the converted value</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmgadget/">XmGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), and <b><a href="/docs/linux/man/3-xmprimitive/">XmPrimitive</a></b>(3).</p>
