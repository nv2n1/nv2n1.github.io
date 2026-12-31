---
title: "xmstringconcat(3)"
name: "xmstringconcat"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringconcat/"
description: "XmStringConcat – A compound string function that appends one string to another \"XmStringConcat\" \"compound string functions\" \"XmStringConcat\""
---

<p><b>XmStringConcat</b> – A compound string function that appends one string to another &quot;XmStringConcat&quot; &quot;compound string functions&quot; &quot;XmStringConcat&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringConcat(
XmString s1,
XmString s2);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringConcat</b> copies <i>s2</i> to the end of <i>s1</i> and returns a copy of the resulting compound string. The original strings are preserved. The function will allocate space to hold the returned compound string. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmStringFree</b>.</p>
<dl> 
<dt><i>s1</i></dt> 
<dd>Specifies the compound string to which a copy of <i>s2</i> is appended</dd> 
<dt><i>s2</i></dt> 
<dd>Specifies the compound string that is appended to the end of <i>s1</i></dd>
</dl> <h2>RETURN</h2>
<p>Returns a new compound string.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3) and <b><a href="/docs/linux/man/3-xmstringfree/">XmStringFree</a></b>(3).</p>
