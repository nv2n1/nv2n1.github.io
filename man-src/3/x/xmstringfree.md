---
title: "xmstringfree(3)"
name: "xmstringfree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringfree/"
description: "XmStringFree – A compound string function that conditionally deallocates memory \"XmStringFree\" \"compound string functions\" \"XmStringFree\""
---

<p><b>XmStringFree</b> – A compound string function that conditionally deallocates memory &quot;XmStringFree&quot; &quot;compound string functions&quot; &quot;XmStringFree&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmStringFree(
XmString string);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringFree</b> conditionally recovers memory used by a compound string. Applications should call <b>XmStringFree</b> when the application no longer needs <i>string</i>.</p>
<dl> 
<dt><i>string</i></dt> 
<dd>Specifies the compound string to be freed</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
