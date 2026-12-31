---
title: "xmtextfieldsetinsertionposition(3)"
name: "xmtextfieldsetinsertionposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldsetinsertionposition/"
description: "XmTextFieldSetInsertionPosition – A TextField function that sets the position of the insertion cursor \"XmTextFieldSetInsertion\\%Position\" \"TextField functions\" \"XmTextFieldSetInsertion\\%Position\""
---

<p><b>XmTextFieldSetInsertionPosition</b> – A TextField function that sets the position of the insertion cursor &quot;XmTextFieldSetInsertion\%Position&quot; &quot;TextField functions&quot; &quot;XmTextFieldSetInsertion\%Position&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
void XmTextFieldSetInsertionPosition(
Widget widget,
XmTextPosition position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldSetInsertionPosition</b> sets the insertion cursor position of the TextField widget. This routine also calls the widget's <b>XmNmotionVerifyCallback</b> callbacks if the insertion cursor position changes.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the insert cursor. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>
