---
title: "xmtabgetvalues(3)"
name: "xmtabgetvalues"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtabgetvalues/"
description: "XmTabGetValues – A convenience function that returns tab values \"XmTabGetValues\""
---

<p><b>XmTabGetValues</b> – A convenience function that returns tab values &quot;XmTabGetValues&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
float XmTabGetValues(
XmTab tab,
unsigned char *units,
XmOffsetModel *offset,
unsigned char *alignment,
char **decimal);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTabGetValues</b> takes an <b>XmTab</b> structure, returns the floating point number that is set as the value of the tab, and then sets values for the <i>units</i>, <i>offset</i>, <i>alignment</i>, and <i>decimal</i> arguments where they are not NULL. The returned floating point number represents the distance that the rendering of the <b>XmString</b> segment associated with <i>tab</i> will be offset. The offset is from either the beginning of the rendering or from the previous tab stop, depending on the setting for the <i>offset</i> model. The distance will use the unit type pointed at by <i>unit</i>.</p>
<dl> 
<dt><i>tab</i></dt> 
<dd>Specifies the tab to get the value from.</dd> 
<dt><i>units</i></dt> 
<dd>Specifies a pointer to the unit type.</dd> 
<dt><i>offset</i></dt> 
<dd>Specifies a pointer to the offset model.</dd> 
<dt><i>alignment</i></dt> 
<dd>Specifies a pointer to the alignment type.</dd> 
<dt><i>decimal</i></dt> 
<dd>Specifies a pointer to the multibyte character used as the decimal point.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a floating point number that is set as the value of the tab.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtab/">XmTab</a></b>(3).</p>
