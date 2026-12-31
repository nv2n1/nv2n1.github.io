---
title: "xmstringconcatandfree(3)"
name: "xmstringconcatandfree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringconcatandfree/"
description: "XmStringConcatAndFree – A compound string function that appends one string to another and frees the original strings \"XmStringConcatAndFree\" \"compound string functions\" \"XmStringConcatAndFree\""
---

<p><b>XmStringConcatAndFree</b> – A compound string function that appends one string to another and frees the original strings &quot;XmStringConcatAndFree&quot; &quot;compound string functions&quot; &quot;XmStringConcatAndFree&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringConcatAndFree(
XmString s1,
XmString s2);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringConcatAndFree</b> copies <i>s2</i> to the end of <i>s1</i> and returns a copy of the resulting compound string. The original strings are freed. The function will allocate space to hold the returned compound string. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmStringFree</b>.</p>
<dl> 
<dt><i>s1</i></dt> 
<dd>Specifies the compound string to which a copy of <i>s2</i> is appended</dd> 
<dt><i>s2</i></dt> 
<dd>Specifies the compound string that is appended to the end of <i>s1</i></dd>
</dl>
<p>The <b>XmStringConcatAndFree</b> function works like the <b>XmStringConcat</b> function, except that it frees the <i>s1</i> and <i>s2</i> strings, and is therefore more efficient. You should use <b>XmStringConcatAndFree</b> instead of <b>XmStringConcat</b> if you want <i>s1</i> and <i>s2</i> to be freed afterwards.</p> <h2>RETURN</h2>
<p>Returns a new compound string.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringconcat/">XmStringConcat</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3), and <b><a href="/docs/linux/man/3-xmstringfree/">XmStringFree</a></b>(3).</p>
