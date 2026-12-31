---
title: "xmtextsetmaxlength(3)"
name: "xmtextsetmaxlength"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextsetmaxlength/"
description: "XmTextSetMaxLength – A Text function that sets the value of the current maximum allowable length of a text string entered from the keyboard \"XmTextSetMaxLength\" \"Text functions\" \"XmTextSetMaxLength\""
---

<p><b>XmTextSetMaxLength</b> – A Text function that sets the value of the current maximum allowable length of a text string entered from the keyboard &quot;XmTextSetMaxLength&quot; &quot;Text functions&quot; &quot;XmTextSetMaxLength&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextSetMaxLength(
Widget widget,
int max_length);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextSetMaxLength</b> sets the value of the current maximum allowable length of the text string in the Text widget. The maximum allowable length prevents the user from entering a text string from the keyboard that is larger than this limit. Strings that are entered using the <b>XmNvalue</b> (or <b>XmNvalueWcs</b>) resource, or the <b>XmTextSetString</b> (or <b>XmTextSetStringWcs</b>) function ignore this resource.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>max_length</i></dt> 
<dd>Specifies the maximum allowable length of the text string</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3), <b><a href="/docs/linux/man/3-xmtextsetstring/">XmTextSetString</a></b>(3), and <b><a href="/docs/linux/man/3-xmtextsetstringwcs/">XmTextSetStringWcs</a></b>(3).</p>
