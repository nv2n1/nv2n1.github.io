---
title: "xmtextfieldgetlastposition(3)"
name: "xmtextfieldgetlastposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldgetlastposition/"
description: "XmTextFieldGetLastPosition – A TextField function that accesses the position of the last text character \"XmTextFieldGetLastPosition\" \"TextField functions\" \"XmTextFieldGetLastPosition\""
---

<p><b>XmTextFieldGetLastPosition</b> – A TextField function that accesses the position of the last text character &quot;XmTextFieldGetLastPosition&quot; &quot;TextField functions&quot; &quot;XmTextFieldGetLastPosition&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
XmTextPosition XmTextFieldGetLastPosition(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldGetLastPosition</b> accesses the position of the last character in the text buffer of the TextField widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns an <b>XmTextPosition</b> value that indicates the position of the last character in the text buffer. This is an integer number of characters from the beginning of the buffer. The first character position is 0 (zero). The last character position is equal to the number of characters in the text buffer.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>
