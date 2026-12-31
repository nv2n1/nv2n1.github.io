---
title: "xmtextgetmaxlength(3)"
name: "xmtextgetmaxlength"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextgetmaxlength/"
description: "XmTextGetMaxLength – A Text function that accesses the value of the current maximum allowable length of a text string entered from the keyboard \"XmTextGetMaxLength\" \"Text functions\" \"XmTextGetMaxLength\""
---

<p><b>XmTextGetMaxLength</b> – A Text function that accesses the value of the current maximum allowable length of a text string entered from the keyboard &quot;XmTextGetMaxLength&quot; &quot;Text functions&quot; &quot;XmTextGetMaxLength&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
int XmTextGetMaxLength(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextGetMaxLength</b> accesses the value of the current maximum allowable length of the text string in the Text widget entered from the keyboard. The maximum allowable length prevents the user from entering a text string larger than this limit. Note that the maximum allowable length is the same as the value of the widget's <b>XmNmaxLength</b> resource.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the integer value that indicates the string's maximum allowable length that can be entered from the keyboard.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
