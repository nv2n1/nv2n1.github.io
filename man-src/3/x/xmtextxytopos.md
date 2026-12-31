---
title: "xmtextxytopos(3)"
name: "xmtextxytopos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextxytopos/"
description: "XmTextXYToPos – A Text function that accesses the character position nearest an x and y position \"XmTextXYToPos\" \"Text functions\" \"XmTextXYToPos\""
---

<p><b>XmTextXYToPos</b> – A Text function that accesses the character position nearest an x and y position &quot;XmTextXYToPos&quot; &quot;Text functions&quot; &quot;XmTextXYToPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
XmTextPosition XmTextXYToPos(
Widget widget,
Position x,
Position y);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextXYToPos</b> accesses the character position nearest to the specified <i>x</i> and <i>y</i> position, relative to the upper left corner of the Text widget.</p>
<p>In the case of horizontal writing, the position is the origin of the character. In the case of vertical writing, the position is the vertical origin of the character.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>x</i></dt> 
<dd>Specifies the <i>x</i> position, relative to the upper left corner of the widget</dd> 
<dt><i>y</i></dt> 
<dd>Specifies the <i>y</i> position, relative to the upper left corner of the widget</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the character position in the text nearest the <i>x</i> and <i>y</i> position specified. This is an integer number of characters from the beginning of the buffer. The first character position is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
