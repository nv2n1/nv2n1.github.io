---
title: "xmsetfontunit(3)"
name: "xmsetfontunit"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmsetfontunit/"
description: "XmSetFontUnit – A function that sets the font unit value for a display \"XmSetFontUnit\""
---

<p><b>XmSetFontUnit</b> – A function that sets the font unit value for a display &quot;XmSetFontUnit&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmSetFontUnit(
Display * display,
int font_unit_value);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmSetFontUnit</b> provides an external function to initialize font unit values. Applications may want to specify resolution-independent data based on a global font size. See the <b>XmNunitType</b> resource description in the reference pages for <b>XmGadget</b>, <b>XmManager</b>, and <b>XmPrimitive</b> for more information on resolution independence.</p>
<p>This function sets the font units for all screens on the display.</p>
<p><b>NOTE:</b> <b>XmSetFontUnit</b> is obsolete and exists for compatibility with previous releases. Instead of using this function, provide initial values or call <b>XtSetValues</b> for the XmScreen resources <b>XmNhorizontalFontUnit</b> and <b>XmNverticalFontUnit</b>.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Defines the display for which this font unit value is to be applied.</dd> 
<dt><i>font_unit_value</i></dt> 
<dd>Specifies the value to be used for both horizontal and vertical font units in the conversion calculations.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmconvertunits/">XmConvertUnits</a></b>(3), <b><a href="/docs/linux/man/3-xmsetfontunits/">XmSetFontUnits</a></b>(3), <b><a href="/docs/linux/man/3-xmgadget/">XmGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), <b><a href="/docs/linux/man/3-xmprimitive/">XmPrimitive</a></b>(3), and <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
