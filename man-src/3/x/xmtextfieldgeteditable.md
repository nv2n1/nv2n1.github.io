---
title: "xmtextfieldgeteditable(3)"
name: "xmtextfieldgeteditable"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfieldgeteditable/"
description: "XmTextFieldGetEditable – A TextField function that accesses the edit permission state \"XmTextFieldGetEditable\" \"TextField functions\" \"XmTextFieldGetEditable\""
---

<p><b>XmTextFieldGetEditable</b> – A TextField function that accesses the edit permission state &quot;XmTextFieldGetEditable&quot; &quot;TextField functions&quot; &quot;XmTextFieldGetEditable&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TextF.h&gt;
Boolean XmTextFieldGetEditable(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextFieldGetEditable</b> accesses the edit permission state of the TextField widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TextField widget ID</dd>
</dl>
<p>For a complete definition of TextField and its associated resources, see <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns a Boolean value that indicates the state of the <b>XmNeditable</b> resource.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3).</p>
