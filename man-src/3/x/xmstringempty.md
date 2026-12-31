---
title: "xmstringempty(3)"
name: "xmstringempty"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringempty/"
description: "XmStringEmpty – A compound string function that provides information on the existence of non-zero-length text components \"XmStringEmpty\" \"compound string functions\" \"XmStringEmpty\""
---

<p><b>XmStringEmpty</b> – A compound string function that provides information on the existence of non-zero-length text components &quot;XmStringEmpty&quot; &quot;compound string functions&quot; &quot;XmStringEmpty&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmStringEmpty(
XmString s1);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringEmpty</b> returns a Boolean value indicating whether any non-zero-length text components exist in the provided compound string. It returns True if there are no text segments in the string. If this routine is passed NULL as the string, it returns True.</p>
<dl> 
<dt><i>s1</i></dt> 
<dd>Specifies the compound string</dd>
</dl> <h2>RETURN</h2>
<p>Returns True if there are no text segments in the string. If this routine is passed NULL as the string, it returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
