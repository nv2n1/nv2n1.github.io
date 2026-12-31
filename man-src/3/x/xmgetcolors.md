---
title: "xmgetcolors(3)"
name: "xmgetcolors"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgetcolors/"
description: "XmGetColors – A function that generates foreground, select, and shadow colors \"XmGetColors\" \"Color functions\" \"XmGetColors\""
---

<p><b>XmGetColors</b> – A function that generates foreground, select, and shadow colors &quot;XmGetColors&quot; &quot;Color functions&quot; &quot;XmGetColors&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmGetColors(
Screen * screen,
Colormap colormap,
Pixel background,
Pixel * foreground,
Pixel * top_shadow,
Pixel * bottom_shadow,
Pixel * select);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetColors</b> takes a screen, a colormap, and a background pixel, and returns pixel values for foreground, select, and shadow colors.</p>
<dl> 
<dt><i>screen</i></dt> 
<dd>Specifies the screen for which these colors should be allocated.</dd> 
<dt><i>colormap</i></dt> 
<dd>Specifies the colormap from which these colors should be allocated.</dd> 
<dt><i>background</i></dt> 
<dd>Specifies the background on which the colors should be based.</dd> 
<dt><i>foreground</i></dt> 
<dd>Specifies a pointer to the returned foreground pixel value. If this argument is NULL, no value is allocated or returned for this color.</dd> 
<dt><i>top_shadow</i></dt> 
<dd>Specifies a pointer to the returned top shadow pixel value. If this argument is NULL, no value is allocated or returned for this color.</dd> 
<dt><i>bottom_shadow</i></dt> 
<dd>Specifies a pointer to the returned bottom shadow pixel value. If this argument is NULL, no value is allocated or returned for this color.</dd> 
<dt><i>select</i></dt> 
<dd>Specifies a pointer to the returned select pixel value. If this argument is NULL, no value is allocated or returned for this color.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmchangecolor/">XmChangeColor</a></b>(3), <b><a href="/docs/linux/man/3-xmgetcolorcalculation/">XmGetColorCalculation</a></b>(3), and <b><a href="/docs/linux/man/3-xmsetcolorcalculation/">XmSetColorCalculation</a></b>(3).</p>
