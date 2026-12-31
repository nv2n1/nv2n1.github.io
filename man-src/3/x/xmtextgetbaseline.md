---
title: "xmtextgetbaseline(3)"
name: "xmtextgetbaseline"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextgetbaseline/"
description: "XmTextGetBaseline – A Text function that accesses the y position of the baseline \"XmTextGetBaseline\" \"Text functions\" \"XmTextGetBaseline\""
---

<p><b>XmTextGetBaseline</b> – A Text function that accesses the y position of the baseline &quot;XmTextGetBaseline&quot; &quot;Text functions&quot; &quot;XmTextGetBaseline&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
int XmTextGetBaseline(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextGetBaseline</b> accesses the <i>y</i> position of the baseline in the Text widget, relative to the <i>y</i> position of the top of the widget.</p>
<p>In vertical mode (when the <b>XmNlayoutDirection</b> resource is <b>XmTOP_TO_BOTTOM</b>) this function returns 0 and the program should use <b>XmTextGetCenterline</b></p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns an integer value that indicates the <i>y</i> position of the baseline in the Text widget. The calculation takes into account the margin height, shadow thickness, highlight thickness, and font ascent of the first font (set) in the fontlist used for drawing text. In this calculation, the <i>y</i> position of the top of the widget is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetcenterline/">XmTextGetCenterline</a></b>(3).</p>
