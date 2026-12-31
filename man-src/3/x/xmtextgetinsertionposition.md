---
title: "xmtextgetinsertionposition(3)"
name: "xmtextgetinsertionposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextgetinsertionposition/"
description: "XmTextGetInsertionPosition – A Text function that accesses the position of the insert cursor \"XmTextGetInsertionPosition\" \"Text functions\" \"XmTextGetInsertionPosition\""
---

<p><b>XmTextGetInsertionPosition</b> – A Text function that accesses the position of the insert cursor &quot;XmTextGetInsertionPosition&quot; &quot;Text functions&quot; &quot;XmTextGetInsertionPosition&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
XmTextPosition XmTextGetInsertionPosition(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextGetInsertionPosition</b> accesses the insertion cursor position of the Text widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns an <b>XmTextPosition</b> value that indicates the state of the <b>XmNcursorPosition</b> resource. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
