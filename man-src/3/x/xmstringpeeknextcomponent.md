---
title: "xmstringpeeknextcomponent(3)"
name: "xmstringpeeknextcomponent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringpeeknextcomponent/"
description: "XmStringPeekNextComponent – A compound string function that returns the component type of the next component to be fetched \"XmStringPeekNextComponent\" \"compound string functions\" \"XmStringPeekNextComponent\""
---

<p><b>XmStringPeekNextComponent</b> – A compound string function that returns the component type of the next component to be fetched &quot;XmStringPeekNextComponent&quot; &quot;compound string functions&quot; &quot;XmStringPeekNextComponent&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmStringComponentType XmStringPeekNextComponent(
XmStringContext context);</code></pre><h2>DESCRIPTION</h2>
<p>This function is obsolete and exists for compatibility with previous releases. It is replaced by <b>XmStringPeekNextTriple</b>. <b>XmStringPeekNextComponent</b> examines the next component that would be fetched by <b>XmStringGetNextComponent</b> and returns the component type.</p>
<dl> 
<dt><i>context</i></dt> 
<dd>Specifies the string context structure that was allocated by the <b>XmStringInitContext</b> function</dd>
</dl> <h2>RETURN</h2>
<p>Returns the type of component found. Refer to the <b><a href="/docs/linux/man/3-xmstringcomponenttype/">XmStringComponentType</a></b>(3) reference page for a list of component types.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcomponenttype/">XmStringComponentType</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmstringgetnextcomponent/">XmStringGetNextComponent</a></b>(3), and <b><a href="/docs/linux/man/3-xmstringinitcontext/">XmStringInitContext</a></b>(3).</p>
