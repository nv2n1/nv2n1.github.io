---
title: "xmtabsetvalue(3)"
name: "xmtabsetvalue"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtabsetvalue/"
description: "XmTabSetValue – A convenience function that sets a tab stop \"XmTabSetValue\""
---

<p><b>XmTabSetValue</b> – A convenience function that sets a tab stop &quot;XmTabSetValue&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmTabSetValue(
XmTab tab,
float value);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTabSetValue</b> sets the <i>value</i> field of the <b>XmTab</b> structure associated with <i>tab</i>.</p>
<dl> 
<dt><i>tab</i></dt> 
<dd>Specifies the tab to set the value of.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the floating point number which represents the distance that the rendering of the <b>XmString</b> segment associated with <i>tab</i> will be offset. The offset is from either the beginning of the rendering or from the previous tab stop, depending on the setting for the <i>offset</i> model. The distance depends on the tab's unit type. Note that negative values are not permitted, and that if a tab stop would cause text to overlap, the x position for the segment is set immediately after the end of the previous segment.</dd>
</dl> <h2>RELATED</h2>
<p>See also the <i>Motif Programmer's Guide</i> for more information about tabs and tab lists. <b><a href="/docs/linux/man/3-xmtab/">XmTab</a></b>(3).</p>
