---
title: "xmstringgetnexttriple(3)"
name: "xmstringgetnexttriple"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringgetnexttriple/"
description: "XmStringGetNextTriple – An XmString function that returns the type, length, and value of the next component in the compound string \"XmStringGetNextTriple\""
---

<p><b>XmStringGetNextTriple</b> – An XmString function that returns the type, length, and value of the next component in the compound string &quot;XmStringGetNextTriple&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmStringComponentType XmStringGetNextTriple(
XmStringContext context,
unsigned int *length,
XtPointer *value);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringGetNextTriple</b> returns the type, length, and value of the next component in the compound string identified by <i>context</i>. This function returns one component at a time.</p>
<dl> 
<dt><i>context</i></dt> 
<dd>Specifies the string context structure that was allocated by the <b>XmStringInitContext</b> function.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies a pointer to the length of the value of the returned component.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies a pointer to the value of the returned component. If the returned value is not NULL, the function allocates space to hold the returned value. When the application no longer needs the returned compound string, the application should call <b>XtFree</b>.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the type of the component found. Refer to the <b><a href="/docs/linux/man/3-xmstringcomponenttype/">XmStringComponentType</a></b>(3) reference page for a list of component types.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdirection/">XmDirection</a></b>(3), <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcomponenttype/">XmStringComponentType</a></b>(3), <b><a href="/docs/linux/man/3-xmstringgetnextcomponent/">XmStringGetNextComponent</a></b>(3), and <b><a href="/docs/linux/man/3-xmstringpeeknexttriple/">XmStringPeekNextTriple</a></b>(3).</p>
