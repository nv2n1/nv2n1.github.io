---
title: "xmmapsegmentencoding(3)"
name: "xmmapsegmentencoding"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmapsegmentencoding/"
description: "XmMapSegmentEncoding – A compound string function that returns the compound text encoding format associated with the specified font list tag \"XmMapSegmentEncoding\" \"compound string functions\" \"XmMapSegmentEncoding\""
---

<p><b>XmMapSegmentEncoding</b> – A compound string function that returns the compound text encoding format associated with the specified font list tag &quot;XmMapSegmentEncoding&quot; &quot;compound string functions&quot; &quot;XmMapSegmentEncoding&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
char * XmMapSegmentEncoding(
char *fontlist_tag);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMapSegmentEncoding</b> searches the segment encoding registry for an entry that matches the specified font list tag and returns a copy of the associated compound text encoding format. The application is responsible for freeing the storage associated with the returned data by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>fontlist_tag</i></dt> 
<dd>Specifies the compound string font list tag</dd>
</dl> <h2>RETURN</h2>
<p>Returns a copy of the associated compound text encoding format if the font list tag is found in the registry; otherwise, returns NULL.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcvtxmstringtoct/">XmCvtXmStringToCT</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmregistersegmentencoding/">XmRegisterSegmentEncoding</a></b>(3), and <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3).</p>
