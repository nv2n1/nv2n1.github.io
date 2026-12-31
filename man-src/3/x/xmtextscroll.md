---
title: "xmtextscroll(3)"
name: "xmtextscroll"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextscroll/"
description: "XmTextScroll – A Text function that scrolls text \"XmTextScroll\" \"Text functions\" \"XmTextScroll\""
---

<p><b>XmTextScroll</b> – A Text function that scrolls text &quot;XmTextScroll&quot; &quot;Text functions&quot; &quot;XmTextScroll&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextScroll(
Widget widget,
int lines);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextScroll</b> scrolls text by a given number of lines in a Text widget. The sign of the number is interpreted according to the value of the <b>XmNlayoutDirection</b> resource.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>lines</i></dt> 
<dd>Specifies the number of lines of text to scroll. A positive value causes text to scroll upward; a negative value causes text to scroll downward. Note that the text will scroll only as long as one line of text remains visible in the window.</dd> 
 
<dd>If a navigator exists, this function uses the <b>XmQTnavigator</b> trait to update the vertical navigator's value.</dd> 
 
<dd>In the case of vertical writing, a positive value causes the text to scroll forward; a negative value causes the lines to scroll backward.</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
