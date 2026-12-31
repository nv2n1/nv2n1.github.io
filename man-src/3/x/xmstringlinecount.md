---
title: "xmstringlinecount(3)"
name: "xmstringlinecount"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringlinecount/"
description: "XmStringLineCount – A compound string function that returns the number of separators plus one in the provided compound string \"XmStringLineCount\" \"compound string functions\" \"XmStringLineCount\""
---

<p><b>XmStringLineCount</b> – A compound string function that returns the number of separators plus one in the provided compound string &quot;XmStringLineCount&quot; &quot;compound string functions&quot; &quot;XmStringLineCount&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
int XmStringLineCount(
XmString string);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringLineCount</b> returns the number of separators plus one in the provided compound string. In effect, it counts the lines of text.</p>
<dl> 
<dt><i>string</i></dt> 
<dd>Specifies the string</dd>
</dl> <h2>RETURN</h2>
<p>Returns the number of lines in the compound string. If <i>string</i> is empty, the function returns 1. If NULL is passed into <i>string</i>, the function returns 0 (zero).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
