---
title: "xmstringseparatorcreate(3)"
name: "xmstringseparatorcreate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringseparatorcreate/"
description: "XmStringSeparatorCreate – A compound string function that creates a compound string \"XmStringSeparatorCreate\" \"compound string functions\" \"XmStringSeparatorCreate\""
---

<p><b>XmStringSeparatorCreate</b> – A compound string function that creates a compound string &quot;XmStringSeparatorCreate&quot; &quot;compound string functions&quot; &quot;XmStringSeparatorCreate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringSeparatorCreate(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringSeparatorCreate</b> creates a compound string with a single component, a separator.</p> <h2>RETURN</h2>
<p>Returns a new compound string. When the application no longer needs the returned compound string, the application should call <b>XmStringFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
