---
title: "xmtextfieldgetbaseline(3)"
name: "xmtextfieldgetbaseline"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldgetbaseline/"
description: "XmTextFieldGetBaseline – A TextField function that accesses the y position of the baseline \"XmTextFieldGetBaseline\" \"TextField functions\" \"XmTextFieldGetBaseline\""
---

<p><b>XmTextFieldGetBaseline</b> – A TextField function that accesses the y position of the baseline &quot;XmTextFieldGetBaseline&quot; &quot;TextField functions&quot; &quot;XmTextFieldGetBaseline&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
int XmTextFieldGetBaseline(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldGetBaseline</b> accesses the <i>y</i> position of the baseline in the TextField widget, relative to the <i>y</i> position of the top of the widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns an integer value that indicates the <i>y</i> position of the baseline in the TextField widget. The calculation takes into account the margin height, shadow thickness, highlight thickness, and font ascent of the first font (set) in the fontlist used for drawing text. In this calculation, the <i>y</i> position of the top of the widget is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>
