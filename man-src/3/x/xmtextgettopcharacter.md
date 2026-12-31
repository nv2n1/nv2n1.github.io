---
title: "xmtextgettopcharacter(3)"
name: "xmtextgettopcharacter"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextgettopcharacter/"
description: "XmTextGetTopCharacter – A Text function that accesses the position of the first character displayed \"XmTextGetTopCharacter\" \"Text functions\" \"XmTextGetTopCharacter\""
---

<p><b>XmTextGetTopCharacter</b> – A Text function that accesses the position of the first character displayed &quot;XmTextGetTopCharacter&quot; &quot;Text functions&quot; &quot;XmTextGetTopCharacter&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
XmTextPosition XmTextGetTopCharacter(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextGetTopCharacter</b> accesses the position of the text at the top of the Text widget. If there is no text in the Text widget (in other words, <b>XmNvalue</b> contains an empty string), then <b>XmTextGetTopCharacter</b> returns 0.</p>
<p>Suppose that the <b>XmNtopCharacter</b> resource has been set to a value greater than the number of characters in the text widget. In this case, <b>XmTextGetTopCharacter</b> returns an <b>XmTextPosition</b> value identifying the position of the first character in the last line of text in a multiline case; otherwise, it identifies the position of the last character in the line.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns an <b>XmTextPosition</b> value that indicates the state of the <b>XmNtopCharacter</b> resource. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
