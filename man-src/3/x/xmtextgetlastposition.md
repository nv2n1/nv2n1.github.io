---
title: "xmtextgetlastposition(3)"
name: "xmtextgetlastposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextgetlastposition/"
description: "XmTextGetLastPosition – A Text function that accesses the last position in the text \"XmTextGetLastPosition\" \"Text functions\" \"XmTextGetLastPosition\""
---

<p><b>XmTextGetLastPosition</b> – A Text function that accesses the last position in the text &quot;XmTextGetLastPosition&quot; &quot;Text functions&quot; &quot;XmTextGetLastPosition&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
XmTextPosition XmTextGetLastPosition(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextGetLastPosition</b> accesses the last position in the text buffer of the Text widget. This is an integer number of characters from the beginning of the buffer, and represents the position that text added to the end of the buffer is placed after. The first character position is 0 (zero). The last character position is equal to the number of characters in the text buffer.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns an <b>XmTextPosition</b> value that indicates the last position in the text buffer.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
