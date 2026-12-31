---
title: "xmtextsethighlight(3)"
name: "xmtextsethighlight"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextsethighlight/"
description: "XmTextSetHighlight – A Text function that highlights text \"XmTextSetHighlight\" \"Text functions\" \"XmTextSetHighlight\""
---

<p><b>XmTextSetHighlight</b> – A Text function that highlights text &quot;XmTextSetHighlight&quot; &quot;Text functions&quot; &quot;XmTextSetHighlight&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextSetHighlight(
Widget widget,
XmTextPosition left,
XmTextPosition right,
XmHighlightMode mode);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextSetHighlight</b> highlights text between the two specified character positions. The <i>mode</i> parameter determines the type of highlighting. Highlighting text merely changes the visual appearance of the text; it does not set the selection.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>left</i></dt> 
<dd>Specifies the position of the left boundary of text to be highlighted. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd> 
<dt><i>right</i></dt> 
<dd>Specifies the position of the right boundary of text to be highlighted. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies the type of highlighting to be done. A value of <b>XmHIGHLIGHT_NORMAL</b> removes highlighting. A value of <b>XmHIGHLIGHT_SELECTED</b> highlights the text using reverse video. A value of <b>XmHIGHLIGHT_SECONDARY_SELECTED</b> highlights the text using underlining.</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
