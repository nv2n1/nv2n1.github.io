---
title: "xmtextgeteditable(3)"
name: "xmtextgeteditable"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextgeteditable/"
description: "XmTextGetEditable – A Text function that accesses the edit permission state \"XmTextGetEditable\" \"Text functions\" \"XmTextGetEditable\""
---

<p><b>XmTextGetEditable</b> – A Text function that accesses the edit permission state &quot;XmTextGetEditable&quot; &quot;Text functions&quot; &quot;XmTextGetEditable&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
Boolean XmTextGetEditable(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextGetEditable</b> accesses the edit permission state of the Text widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns a Boolean value that indicates the state of the <b>XmNeditable</b> resource.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
