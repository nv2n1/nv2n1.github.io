---
title: "xmstringpeeknexttriple(3)"
name: "xmstringpeeknexttriple"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringpeeknexttriple/"
description: "XmStringPeekNextTriple – A function that returns the component type of the next component \"XmStringPeekNextTriple\""
---

<p><b>XmStringPeekNextTriple</b> – A function that returns the component type of the next component &quot;XmStringPeekNextTriple&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmStringComponentType XmStringPeekNextTriple(
XmStringContext context);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringPeekNextTriple</b> examines the next component that would be fetched by <b>XmStringGetNextTriple</b> and returns the component type.</p>
<dl> 
<dt><i>context</i></dt> 
<dd>Specifies the string context structure that was allocated by the <b>XmStringInitContext</b> function.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the type of the component found. Refer to the <b><a href="/docs/linux/man/3-xmstringcomponenttype/">XmStringComponentType</a></b>(3) reference page for a list of component types.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcomponenttype/">XmStringComponentType</a></b>(3), and <b><a href="/docs/linux/man/3-xmstringgetnexttriple/">XmStringGetNextTriple</a></b>(3).</p>
