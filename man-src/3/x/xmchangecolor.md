---
title: "xmchangecolor(3)"
name: "xmchangecolor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmchangecolor/"
description: "XmChangeColor – Recalculates all associated colors of a widget \"XmChangeColor\" \"Color functions\" \"XmChangeColor\""
---

<p><b>XmChangeColor</b> – Recalculates all associated colors of a widget &quot;XmChangeColor&quot; &quot;Color functions&quot; &quot;XmChangeColor&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmChangeColor(
Widget widget,
Pixel background);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmChangeColor</b> handles all color modifications for the specified widget when a new background pixel value is specified. This function recalculates the foreground, select, and shadow colors based on the new background color and sets the corresponding resources for the widget. If a color calculation procedure has been set by a call to <b>XmSetColorCalculation</b>, <b>XmChangeColor</b> uses that procedure to calculate the new colors. Otherwise, the routine uses a default procedure.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget ID whose colors will be updated</dd> 
<dt><i>background</i></dt> 
<dd>Specifies the background color pixel value</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmgetcolorcalculation/">XmGetColorCalculation</a></b>(3), <b><a href="/docs/linux/man/3-xmgetcolors/">XmGetColors</a></b>(3), and <b><a href="/docs/linux/man/3-xmsetcolorcalculation/">XmSetColorCalculation</a></b>(3).</p>
