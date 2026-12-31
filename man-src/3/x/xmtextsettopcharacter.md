---
title: "xmtextsettopcharacter(3)"
name: "xmtextsettopcharacter"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextsettopcharacter/"
description: "XmTextSetTopCharacter – A Text function that sets the position of the first character displayed \"XmTextSetTopCharacter\" \"Text functions\" \"XmTextSetTopCharacter\""
---

<p><b>XmTextSetTopCharacter</b> – A Text function that sets the position of the first character displayed &quot;XmTextSetTopCharacter&quot; &quot;Text functions&quot; &quot;XmTextSetTopCharacter&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextSetTopCharacter(
Widget widget,
XmTextPosition top_character);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextSetTopCharacter</b> sets the position of the text at the top of the Text widget. If the <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b>, the line of text that contains <i>top_character</i> is displayed at the top of the widget without the text shifting left or right. If the edit mode is <b>XmSINGLE_LINE_EDIT</b>, the text moves horizontally so that <i>top_character</i> is the first character displayed.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>top_character</i></dt> 
<dd>Specifies the position in the text to display at the top of the widget. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
