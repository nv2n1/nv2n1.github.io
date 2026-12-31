---
title: "xmstringinitcontext(3)"
name: "xmstringinitcontext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringinitcontext/"
description: "XmStringInitContext – A compound string function that creates a data structure for scanning an XmString component by component \"XmStringInitContext\" \"compound string functions\" \"XmStringInitContext\""
---

<p><b>XmStringInitContext</b> – A compound string function that creates a data structure for scanning an XmString component by component &quot;XmStringInitContext&quot; &quot;compound string functions&quot; &quot;XmStringInitContext&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmStringInitContext(
XmStringContext * context,
XmString string);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringInitContext</b> creates a context to allow applications to read out the contents of a compound string component by component. A Boolean status is returned to indicate that the context could not be initalized.</p>
<p>If the function returns True, the function will allocate space to hold the returned <i>context</i>. The application is responsible for managing the allocated space. The memory can be recovered by calling <b>XmStringFreeContext</b>.</p>
<dl> 
<dt><i>context</i></dt> 
<dd>Specifies a pointer to the allocated context</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the string</dd>
</dl> <h2>RETURN</h2>
<p>Returns True if the context was allocated</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
