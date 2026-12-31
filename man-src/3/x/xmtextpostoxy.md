---
title: "xmtextpostoxy(3)"
name: "xmtextpostoxy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextpostoxy/"
description: "XmTextPosToXY – A Text function that accesses the x and y position of a character position \"XmTextPosToXY\" \"Text functions\" \"XmTextPosToXY\""
---

<p><b>XmTextPosToXY</b> – A Text function that accesses the x and y position of a character position &quot;XmTextPosToXY&quot; &quot;Text functions&quot; &quot;XmTextPosToXY&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
Boolean XmTextPosToXY(
Widget widget,
XmTextPosition position,
Position *x,
Position *y);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextPosToXY</b> accesses the <i>x</i> and <i>y</i> position, relative to the upper left corner of the Text widget, of a given character position in the text buffer.</p>
<p>In the case of horizontal writing, the position is the origin of the character. In the case of vertical writing, the position is the vertical origin of the character.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the character position in the text for which the <i>x</i> and <i>y</i> position is accessed. This is an integer number of characters from the beginning of the buffer. The first character position is 0 (zero).</dd> 
<dt><i>x</i></dt> 
<dd>Specifies the pointer in which the <i>x</i> position is returned. The returned position is the distance from the left side of the widget to the left border of the character. This value is meaningful only if the function returns True.</dd> 
<dt><i>y</i></dt> 
<dd>Specifies the pointer in which the <i>y</i> position is returned. The returned position is the distance from the top of the widget to the character's baseline. This value is meaningful only if the function returns True.</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns True if the character position is displayed in the Text widget; otherwise, it returns False, and no <i>x</i> or <i>y</i> value is returned.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
