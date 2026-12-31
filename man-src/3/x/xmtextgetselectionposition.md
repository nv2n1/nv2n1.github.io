---
title: "xmtextgetselectionposition(3)"
name: "xmtextgetselectionposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextgetselectionposition/"
description: "XmTextGetSelectionPosition – A Text function that accesses the position of the primary selection \"XmTextGetSelectionPosition\" \"Text functions\" \"XmTextGetSelectionPosition\""
---

<p><b>XmTextGetSelectionPosition</b> – A Text function that accesses the position of the primary selection &quot;XmTextGetSelectionPosition&quot; &quot;Text functions&quot; &quot;XmTextGetSelectionPosition&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
Boolean XmTextGetSelectionPosition(
Widget widget,
XmTextPosition *left,
XmTextPosition *right);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextGetSelectionPosition</b> accesses the left and right position of the primary selection in the text buffer of the Text widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>left</i></dt> 
<dd>Specifies the pointer in which the position of the left boundary of the primary selection is returned. This is an integer number of characters from the beginning of the buffer. The first character position is 0 (zero).</dd> 
<dt><i>right</i></dt> 
<dd>Specifies the pointer in which the position of the right boundary of the primary selection is returned. This is an integer number of characters from the beginning of the buffer. The first character position is 0 (zero).</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns True if the widget owns the primary selection; otherwise, it returns False.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
