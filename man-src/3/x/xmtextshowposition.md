---
title: "xmtextshowposition(3)"
name: "xmtextshowposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextshowposition/"
description: "XmTextShowPosition – A Text function that forces text at a given position to be displayed \"XmTextShowPosition\" \"Text functions\" \"XmTextShowPosition\""
---

<p><b>XmTextShowPosition</b> – A Text function that forces text at a given position to be displayed &quot;XmTextShowPosition&quot; &quot;Text functions&quot; &quot;XmTextShowPosition&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextShowPosition(
Widget widget,
XmTextPosition position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextShowPosition</b> forces text at the specified position to be displayed. If the <b>XmNautoShowCursorPosition</b> resource is True, the application should also set the insert cursor to this position.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the character position to be displayed. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd>
</dl>
<p>If a navigator exists, this function uses the <b>XmQTnavigator</b> trait to update the horizontal navigator's value.</p>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
