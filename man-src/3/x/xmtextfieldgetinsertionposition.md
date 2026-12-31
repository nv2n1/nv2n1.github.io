---
title: "xmtextfieldgetinsertionposition(3)"
name: "xmtextfieldgetinsertionposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldgetinsertionposition/"
description: "XmTextFieldGetInsertionPosition – A TextField function that accesses the position of the insertion cursor \"XmTextFieldGetInsertion\\%Position\" \"TextField functions\" \"XmTextFieldGetInsertion\\%Position\""
---

<p><b>XmTextFieldGetInsertionPosition</b> – A TextField function that accesses the position of the insertion cursor &quot;XmTextFieldGetInsertion\%Position&quot; &quot;TextField functions&quot; &quot;XmTextFieldGetInsertion\%Position&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
XmTextPosition XmTextFieldGetInsertionPosition(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldGetInsertionPosition</b> accesses the insertion cursor position of the TextField widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns an <b>XmTextPosition</b> value that indicates the state of the <b>XmNcursorPosition</b> resource. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>
