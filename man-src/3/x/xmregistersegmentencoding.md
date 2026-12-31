---
title: "xmregistersegmentencoding(3)"
name: "xmregistersegmentencoding"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmregistersegmentencoding/"
description: "XmRegisterSegmentEncoding – A compound string function that registers a compound text encoding format for a specified font list element tag \"XmRegisterSegment\\%Encoding\" \"compound string functions\"..."
---

<p><b>XmRegisterSegmentEncoding</b> – A compound string function that registers a compound text encoding format for a specified font list element tag &quot;XmRegisterSegment\%Encoding&quot; &quot;compound string functions&quot; &quot;XmRegisterSegment\%Encoding&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
char * XmRegisterSegmentEncoding(
char *fontlist_tag,
char *ct_encoding);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRegisterSegmentEncoding</b> registers a compound text encoding format with the specified font list element tag. The <b>XmCvtXmStringToCT</b> function uses this registry to map the font list tags of compound string segments to compound text encoding formats. Registering a font list tag that already exists in the registry overwrites the original entry. You can unregister a font list tag by passing a NULL value for the <i>ct_encoding</i> parameter.</p>
<dl> 
<dt><i>fontlist_tag</i></dt> 
<dd>Specifies the font list element tag to be registered. The tag must be a NULL-terminated ISO8859-1 string.</dd> 
<dt><i>ct_encoding</i></dt> 
<dd>Specifies the compound text character set to be used for segments with the font list tag. The value must be a NULL-terminated ISO8859-1 string. A value of <b>XmFONTLIST_DEFAULT_TAG</b> maps the specified font list tag to the code set of the locale.</dd>
</dl> <h2>RETURN</h2>
<p>Returns NULL for a new font list tag or the old <i>ct_encoding</i> value for an already registered font list tag. The application is responsible for freeing the storage associated with the returned data (if any) by calling <b>XtFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcvtxmstringtoct/">XmCvtXmStringToCT</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmmapsegmentencoding/">XmMapSegmentEncoding</a></b>(3), and <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3).</p>
