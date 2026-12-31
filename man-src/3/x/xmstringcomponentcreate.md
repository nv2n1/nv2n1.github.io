---
title: "xmstringcomponentcreate(3)"
name: "xmstringcomponentcreate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringcomponentcreate/"
description: "XmStringComponentCreate – A compound string function that creates arbitrary components \"XmStringComponentCreate\""
---

<p><b>XmStringComponentCreate</b> – A compound string function that creates arbitrary components &quot;XmStringComponentCreate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringComponentCreate(
XmStringComponentType c_type,
unsigned int length,
XtPointer value);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringComponentCreate</b> creates a new <b>XmString</b> component of type <i>c_type</i>, containing <i>value</i>. If <i>value</i> is invalid for the particular component type, this function fails and returns NULL.</p>
<dl> 
<dt><i>c_type</i></dt> 
<dd>Specifies the type of component to be created.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the length in bytes of <i>value</i>. Note that this must be precisely the length of the <i>value</i> string, <i>not</i> including any trailing null characters.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the value to be used in the creation of the component.</dd>
</dl>
<p>Refer to the <b><a href="/docs/linux/man/3-xmstringcomponenttype/">XmStringComponentType</a></b>(3) reference page for a list of the possible <b>XmString</b> component types.</p> <h2>RETURN</h2>
<p>If <i>value</i> is invalid for <i>c_type</i>, fails and returns NULL. Otherwise, this function returns a new compound string. When the application no longer needs the returned compound string, the application should call <b>XmStringFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3), <b>XmStringGetNextTriple</b>, <b>XmStringComponentType</b>, and <b><a href="/docs/linux/man/3-xmstringfree/">XmStringFree</a></b>(3).</p>
