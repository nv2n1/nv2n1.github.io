---
title: "xmtextfieldsethighlight(3)"
name: "xmtextfieldsethighlight"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldsethighlight/"
description: "XmTextFieldSetHighlight – A TextField function that highlights text \"XmTextFieldSetHighlight\" \"TextField functions\" \"XmTextFieldSetHighlight\""
---

<p><b>XmTextFieldSetHighlight</b> – A TextField function that highlights text &quot;XmTextFieldSetHighlight&quot; &quot;TextField functions&quot; &quot;XmTextFieldSetHighlight&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
void XmTextFieldSetHighlight(
Widget widget,
XmTextPosition left,
XmTextPosition right,
XmHighlightMode mode);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldSetHighlight</b> highlights text between the two specified character positions. The <i>mode</i> parameter determines the type of highlighting. Highlighting text merely changes the visual appearance of the text; it does not set the selection.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd> 
<dt><i>left</i></dt> 
<dd>Specifies the position of the left boundary of text to be highlighted. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd> 
<dt><i>right</i></dt> 
<dd>Specifies the position of the right boundary of text to be highlighted. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies the type of highlighting to be done. A value of <b>XmHIGHLIGHT_NORMAL</b> removes highlighting. A value of <b>XmHIGHLIGHT_SELECTED</b> highlights the test using reverse video. A value of <b>XmHIGHLIGHT_SECONDARY_SELECTED</b> highlights the text using underlining.</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>
