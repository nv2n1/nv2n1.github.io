---
title: "xmtextfieldxytopos(3)"
name: "xmtextfieldxytopos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldxytopos/"
description: "XmTextFieldXYToPos – A TextField function that accesses the character position nearest an x and y position \"XmTextFieldXYToPos\" \"TextField functions\" \"XmTextFieldXYToPos\""
---

<p><b>XmTextFieldXYToPos</b> – A TextField function that accesses the character position nearest an x and y position &quot;XmTextFieldXYToPos&quot; &quot;TextField functions&quot; &quot;XmTextFieldXYToPos&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
XmTextPosition XmTextFieldXYToPos(
Widget widget,
Position x,
Position y);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldXYToPos</b> accesses the character position nearest to the specified <i>x</i> and <i>y</i> position, relative to the upper left corner of the TextField widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>x</i></dt> 
<dd>Specifies the <i>x</i> position, relative to the upper left corner of the widget.</dd> 
<dt><i>y</i></dt> 
<dd>Specifies the <i>y</i> position, relative to the upper left corner of the widget.</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the character position in the text nearest the <i>x</i> and <i>y</i> position specified. This is an integer number of characters from the beginning of the buffer. The first character position is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>
