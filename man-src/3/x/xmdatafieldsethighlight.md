---
title: "xmdatafieldsethighlight(3)"
name: "xmdatafieldsethighlight"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdatafieldsethighlight/"
description: "XmDataFieldSetHighlight – A DataField function that highlights text \"XmDataFieldSetHighlight\" \"DataField functions\" \"XmDataFieldSetHighlight\""
---

<p><b>XmDataFieldSetHighlight</b> – A DataField function that highlights text &quot;XmDataFieldSetHighlight&quot; &quot;DataField functions&quot; &quot;XmDataFieldSetHighlight&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
void XmDataFieldSetHighlight(
Widget widget,
XmTextPosition left,
XmTextPosition right,
XmHighlightMode mode);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDataFieldSetHighlight</b> highlights text between the two specified character positions. The <i>mode</i> parameter determines the type of highlighting. Highlighting text merely changes the visual appearance of the text; it does not set the selection.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the DataField widget ID</dd> 
<dt><i>left</i></dt> 
<dd>Specifies the position of the left boundary of text to be highlighted. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd> 
<dt><i>right</i></dt> 
<dd>Specifies the position of the right boundary of text to be highlighted. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies the type of highlighting to be done. A value of <b>XmHIGHLIGHT_NORMAL</b> removes highlighting. A value of <b>XmHIGHLIGHT_SELECTED</b> highlights the test using reverse video. A value of <b>XmHIGHLIGHT_SECONDARY_SELECTED</b> highlights the text using underlining.</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p>
