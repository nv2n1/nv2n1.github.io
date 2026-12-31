---
title: "xmstringcreatelocalized(3)"
name: "xmstringcreatelocalized"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringcreatelocalized/"
description: "XmStringCreateLocalized – A compound string function that creates a compound string in the current locale \"XmStringCreateLocalized\" \"compound string functions\" \"XmStringCreateLocalized\""
---

<p><b>XmStringCreateLocalized</b> – A compound string function that creates a compound string in the current locale &quot;XmStringCreateLocalized&quot; &quot;compound string functions&quot; &quot;XmStringCreateLocalized&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringCreateLocalized(
char *text);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringCreateLocalized</b> creates a compound string containing the specified text in the current language environment. An identical compound string would result from the function <b>XmStringCreate</b> called with <b>XmFONTLIST_DEFAULT_TAG</b> explicitly as the tag component.</p>
<p>The function will allocate space to hold the returned compound string. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmStringFree</b>.</p>
<dl> 
<dt><i>text</i></dt> 
<dd>Specifies a NULL-terminated string of text encoded in the current language environment to be used as the text component of the compound string</dd>
</dl> <h2>RETURN</h2>
<p>Returns a new compound string.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
