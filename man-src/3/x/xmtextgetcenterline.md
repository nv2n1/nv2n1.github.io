---
title: "xmtextgetcenterline(3)"
name: "xmtextgetcenterline"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextgetcenterline/"
description: "XmTextGetCenterline – Return the height (length) of a character string when the writing direction is vertical"
---

<p><b>XmTextGetCenterline</b> – Return the height (length) of a character string when the writing direction is vertical</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
int XmTextGetCenterline(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextGetCenterline</b> accesses the x position of the centerline in the <b>Text</b> widget, relative to the x position of the top of the widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the <b>Text</b> widget ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>In the case of horizontal writing, this function accesses 0.</p>
<p>In the case of vertical writing, this function accesses the x position of the first centerline in the Text widget, relative to the x position of the left of the widget. The calculation takes into account the margin width, shadow thickness, highlight thickness, and a half of font width of the first font(set) in the fontlist used for drawing text.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetbaseline/">XmTextGetBaseline</a></b>(3)</p>
