---
title: "xmstringfreecontext(3)"
name: "xmstringfreecontext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringfreecontext/"
description: "XmStringFreeContext – A compound string function that releases the string scanning context data structure \"XmStringFreeContext\" \"compound string functions\" \"XmStringFreeContext\""
---

<p><b>XmStringFreeContext</b> – A compound string function that releases the string scanning context data structure &quot;XmStringFreeContext&quot; &quot;compound string functions&quot; &quot;XmStringFreeContext&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmStringFreeContext(
XmStringContext context);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringFreeContext</b> releases the string scanning context data structure.</p>
<dl> 
<dt><i>context</i></dt> 
<dd>Specifies the string context structure that was allocated by the <b>XmStringInitContext</b> function</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3) and <b><a href="/docs/linux/man/3-xmstringinitcontext/">XmStringInitContext</a></b>(3).</p>
