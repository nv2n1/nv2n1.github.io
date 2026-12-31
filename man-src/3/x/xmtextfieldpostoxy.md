---
title: "xmtextfieldpostoxy(3)"
name: "xmtextfieldpostoxy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldpostoxy/"
description: "XmTextFieldPosToXY – A TextField function that accesses the x and y position of a character position \"XmTextFieldPosToXY\" \"TextField functions\" \"XmTextFieldPosToXY\""
---

<p><b>XmTextFieldPosToXY</b> – A TextField function that accesses the x and y position of a character position &quot;XmTextFieldPosToXY&quot; &quot;TextField functions&quot; &quot;XmTextFieldPosToXY&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
Boolean XmTextFieldPosToXY(
Widget widget,
XmTextPosition position,
Position *x,
Position *y);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldPosToXY</b> accesses the <i>x</i> and <i>y</i> position, relative to the upper left corner of the TextField widget, of a given character position in the text buffer.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the character position in the text for which the <i>x</i> and <i>y</i> position is accessed. This is an integer number of characters from the beginning of the buffer. The first character position is 0.</dd> 
<dt><i>x</i></dt> 
<dd>Specifies the pointer in which the <i>x</i> position is returned. The returned position is the distance from the left side of the widget to the left border of the character. This value is meaningful only if the function returns True.</dd> 
<dt><i>y</i></dt> 
<dd>Specifies the pointer in which the <i>y</i> position is returned. The returned position is the distance from the top of the widget to the character's baseline. This value is meaningful only if the function returns True.</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns True if the character position is displayed in the TextField widget; otherwise, it returns False, and no <i>x</i> or <i>y</i> value is returned.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>
