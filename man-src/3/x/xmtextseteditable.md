---
title: "xmtextseteditable(3)"
name: "xmtextseteditable"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextseteditable/"
description: "XmTextSetEditable – A Text function that sets the edit permission \"XmTextSetEditable\" \"Text functions\" \"XmTextSetEditable\""
---

<p><b>XmTextSetEditable</b> – A Text function that sets the edit permission &quot;XmTextSetEditable&quot; &quot;Text functions&quot; &quot;XmTextSetEditable&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextSetEditable(
Widget widget,
Boolean editable);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextSetEditable</b> sets the edit permission state of the Text widget. When set to True, the text string can be edited.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>editable</i></dt> 
<dd>Specifies a Boolean value that when True allows text string edits</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
