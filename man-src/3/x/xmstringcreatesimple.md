---
title: "xmstringcreatesimple(3)"
name: "xmstringcreatesimple"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringcreatesimple/"
description: "XmStringCreateSimple – A compound string function that creates a compound string in the language environment of a widget \"XmStringCreateSimple\" \"compound string functions\" \"XmStringCreateSimple\""
---

<p><b>XmStringCreateSimple</b> – A compound string function that creates a compound string in the language environment of a widget &quot;XmStringCreateSimple&quot; &quot;compound string functions&quot; &quot;XmStringCreateSimple&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringCreateSimple(
char * text);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringCreateSimple</b> creates a compound string with a text component and a charset tag. It derives the character set from the current language environment.</p>
<p>The routine attempts to derive a character set from the value of the LANG environment variable. If this does not result in a valid character set, the routine uses a vendor-specific default. If the vendor has not specified a different value, this default is ISO8859-1.</p>
<p>The function will allocate space to hold the returned compound string. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmStringFree</b>.</p>
<p><b>NOTE:</b> This routine is obsolete and exists for compatibility with previous releases. It has been replaced by <b>XmStringCreateLocalized</b>.</p>
<dl> 
<dt><i>text</i></dt> 
<dd>Specifies a NULL-terminated string to be used as the text component of the compound string.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a new compound string.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3) and <b><a href="/docs/linux/man/3-xmstringcreatelocalized/">XmStringCreateLocalized</a></b>(3).</p>
