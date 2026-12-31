---
title: "xmstringcopy(3)"
name: "xmstringcopy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringcopy/"
description: "XmStringCopy – A compound string function that makes a copy of a string \"XmStringCopy\" \"compound string functions\" \"XmStringCopy\""
---

<p><b>XmStringCopy</b> – A compound string function that makes a copy of a string &quot;XmStringCopy&quot; &quot;compound string functions&quot; &quot;XmStringCopy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringCopy(
XmString s1);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringCopy</b> makes a copy of an existing compound string. When the application no longer needs the returned compound string, the application should call <b>XmStringFree</b>.</p>
<dl> 
<dt><i>s1</i></dt> 
<dd>Specifies the compound string to be copied</dd>
</dl> <h2>RETURN</h2>
<p>Returns a compound string.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3) and <b><a href="/docs/linux/man/3-xmstringfree/">XmStringFree</a></b>(3).</p>
