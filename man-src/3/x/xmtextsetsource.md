---
title: "xmtextsetsource(3)"
name: "xmtextsetsource"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextsetsource/"
description: "XmTextSetSource – A Text function that sets the source of the widget \"XmTextSetSource\" \"Text functions\" \"XmTextSetSource\""
---

<p><b>XmTextSetSource</b> – A Text function that sets the source of the widget &quot;XmTextSetSource&quot; &quot;Text functions&quot; &quot;XmTextSetSource&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextSetSource(
Widget widget,
XmTextSource source,
XmTextPosition top_character,
XmTextPosition cursor_position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextSetSource</b> sets the source of the Text widget. Text widgets can share sources of text so that editing in one widget is reflected in another. This function sets the source of one widget so that it can share the source of another widget.</p>
<p>Setting a new text source destroys the old text source if no other Text widgets are using that source. To replace a text source but keep it for later use, create an unmanaged Text widget and set its source to the text source you want to keep.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID.</dd> 
<dt><i>source</i></dt> 
<dd>Specifies the source with which the widget displays text. This can be a value returned by the <b><a href="/docs/linux/man/3-xmtextgetsource/">XmTextGetSource</a></b>(3) function. If no source is specified, the widget creates a default string source.</dd> 
<dt><i>top_character</i></dt> 
<dd>Specifies the position in the text to display at the top of the widget. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd> 
<dt><i>cursor_position</i></dt> 
<dd>Specifies the position in the text at which the insert cursor is located. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
