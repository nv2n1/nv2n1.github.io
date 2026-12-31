---
title: "xmtextsetinsertionposition(3)"
name: "xmtextsetinsertionposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextsetinsertionposition/"
description: "XmTextSetInsertionPosition – A Text function that sets the position of the insert cursor \"XmTextSetInsertionPosition\" \"Text functions\" \"XmTextSetInsertionPosition\""
---

<p><b>XmTextSetInsertionPosition</b> – A Text function that sets the position of the insert cursor &quot;XmTextSetInsertionPosition&quot; &quot;Text functions&quot; &quot;XmTextSetInsertionPosition&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextSetInsertionPosition(
Widget widget,
XmTextPosition position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextSetInsertionPosition</b> sets the insertion cursor position of the Text widget. This routine also calls the widget's <b>XmNmotionVerifyCallback</b> callbacks if the insertion cursor position changes.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the insertion cursor. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
