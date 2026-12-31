---
title: "xmsetfontunits(3)"
name: "xmsetfontunits"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmsetfontunits/"
description: "XmSetFontUnits – A function that sets the font unit value for a display \"XmSetFontUnits\""
---

<p><b>XmSetFontUnits</b> – A function that sets the font unit value for a display &quot;XmSetFontUnits&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmSetFontUnits(
Display * display,
int h_value,
int v_value);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmSetFontUnits</b> provides an external function to initialize font unit values. Applications may want to specify resolution-independent data based on a global font size. This function must be called before any widgets with resolution-independent data are created. See the <b>XmNunitType</b> resource description in the reference pages for <b>XmGadget</b>, <b>XmManager</b>, and <b>XmPrimitive</b> for more information on resolution independence.</p>
<p>This function sets the font units for all screens on the display.</p>
<p><b>NOTE:</b> <b>XmSetFontUnits</b> is obsolete and exists for compatibility with previous releases. Instead of using this function, provide initial values or call <b>XtSetValues</b> for the XmScreen resources <b>XmNhorizontalFontUnit</b> and <b>XmNverticalFontUnit</b>.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Defines the display for which this font unit value is to be applied.</dd> 
<dt><i>h_value</i></dt> 
<dd>Specifies the value to be used for horizontal units in the conversion calculations.</dd> 
<dt><i>h_value</i></dt> 
<dd>Specifies the value to be used for vertical units in the conversion calculations.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmconvertunits/">XmConvertUnits</a></b>(3), <b><a href="/docs/linux/man/3-xmsetfontunit/">XmSetFontUnit</a></b>(3), <b><a href="/docs/linux/man/3-xmgadget/">XmGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), <b><a href="/docs/linux/man/3-xmprimitive/">XmPrimitive</a></b>(3), and <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
