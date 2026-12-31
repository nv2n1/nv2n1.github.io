---
title: "xmstringisvoid(3)"
name: "xmstringisvoid"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringisvoid/"
description: "XmStringIsVoid – A compound string function that provides information on the existence of non-zero-length text components, tab components, or separator components \"XmStringIsVoid\" \"compound string functions\"..."
---

<p><b>XmStringIsVoid</b> – A compound string function that provides information on the existence of non-zero-length text components, tab components, or separator components &quot;XmStringIsVoid&quot; &quot;compound string functions&quot; &quot;XmStringIsVoid&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmStringIsVoid(
XmString s1);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringIsVoid</b> returns a Boolean value indicating whether or not string <i>s1</i> is void.</p>
<dl> 
<dt><i>s1</i></dt> 
<dd>Specifies the compound string</dd>
</dl> <h2>RETURN</h2>
<p>Returns True if any non-zero-length text components, tab components, or separator components exist in <i>s1</i>. That is, the function returns True if the string has no text, tabs, or separators. If <i>s1</i> contains the NULL string, the function returns True.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
