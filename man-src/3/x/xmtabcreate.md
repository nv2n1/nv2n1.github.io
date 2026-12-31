---
title: "xmtabcreate(3)"
name: "xmtabcreate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtabcreate/"
description: "XmTabCreate – A convenience function that creates a tab stop \"XmTabCreate\""
---

<p><b>XmTabCreate</b> – A convenience function that creates a tab stop &quot;XmTabCreate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmTab XmTabCreate(
float value,
unsigned char units,
XmOffsetModel offset_model,
unsigned char alignment,
char *decimal);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTabCreate</b> creates a tab stop at a position defined by the <i>value</i> and <i>units</i> arguments.</p>
<dl> 
<dt><i>value</i></dt> 
<dd>Specifies the floating point value to be used in conjunction with <i>units</i> to calculate the location of the tab stop. Note that negative values are not permitted.</dd> 
<dt><i>units</i></dt> 
<dd>Specifies the unit type (for example, <b>XmMILLIMETERS</b>) to be used in conjunction with <i>value</i> to calculate the location of the tab stop. You can specify any unit described by the <b>XmConvertUnits</b> reference page. For resources of type, dimension, or position, you can specify units as described in the <b>XmNunitType</b> resource of the <b>XmGadget</b>, <b>XmManager</b>, or <b>XmPrimitive</b> reference page.</dd> 
<dt><i>offset_model</i></dt> 
<dd>Specifies whether the tab value represents an absolute position or a relative offset from the previous tab. Valid values are <b>XmABSOLUTE</b> and <b>XmRELATIVE</b>.</dd> 
<dt><i>alignment</i></dt> 
<dd>Specifies how the text should be aligned relative to this tab stop. Valid values are <b>XmALIGNMENT_BEGINNING</b>.</dd> 
<dt><i>decimal</i></dt> 
<dd>Specifies the multibyte character in the current language environment to be used as the decimal point for a decimal aligned tab stop. This is currently unused.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a newly allocated <b>XmTab</b>. The application is responsible for managing this allocated space. The application can recover this allocated space by calling <b>XmTabFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtab/">XmTab</a></b>(3) and <b><a href="/docs/linux/man/3-xmtabfree/">XmTabFree</a></b>(3).</p>
