---
title: "xmfontlist(3)"
name: "xmfontlist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontlist/"
description: "XmFontList – Data type for a font list \"XmFontList\" \"data types\" \"XmFontList\""
---

<p><b>XmFontList</b> – Data type for a font list &quot;XmFontList&quot; &quot;data types&quot; &quot;XmFontList&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFontList</b> is the data type for a font list. A font list consists of font list entries. Each entry contains a font or a font set (a group of fonts) and is identified with a tag, which is optional. If this tag is NULL, the tag is set to <b>XmFONTLIST_DEFAULT_TAG</b>.</p>
<p>The value of <b>XmFONTLIST_DEFAULT_TAG</b> is <b>XmFONTLIST_DEFAULT_TAG_STRING</b>.</p>
<p>When a compound string is displayed, the font list element tag of the compound string segment is matched with a font list entry tag in the font list and the matching font list entry is used to display the compound string. A font list entry is chosen as follows:</p>
<dl> 
<dt> •</dt> 
<dd>The first font list entry whose tag matches the tag of the compound string segment is used.</dd> 
<dt> •</dt> 
<dd>If no match has been found and if the tag of the compound string segment is <b>XmFONTLIST_DEFAULT_TAG</b>, the first font list entry whose tag matches the tag that would result from creating an entry with <b>XmSTRING_DEFAULT_CHARSET</b> is used. For example, if creating an entry with <b>XmSTRING_DEFAULT_CHARSET</b> would result in the tag <b>ISO8859-1</b>, the compound string segment tag <b>XmFONTLIST_DEFAULT_TAG</b> matches the font list entry tag <b>ISO8859-1</b>.</dd> 
<dt> •</dt> 
<dd>If no match has been found and if the tag of the compound string segment matches the tag that would result from creating a segment with <b>XmSTRING_DEFAULT_CHARSET</b>, the first font list entry whose tag is <b>XmFONTLIST_DEFAULT_TAG</b> is used.</dd> 
<dt> •</dt> 
<dd>If no match has been found, the first entry in the font list is used.</dd>
</dl>
<p>The font list interface consists of the routines listed in <b>Related Information</b>.</p>
<p>Font lists are specified in resource files with the following syntax:</p>

<pre><i>resource_spec</i><b>:</b>  <i>font_entry</i> [, <i>font_entry</i> ]+</pre>
<p>The resource value string consists of one or more font list entries separated by commas. Each <i>font_entry</i> identifies a font or font set and an optional font list entry tag. A tag specified for a single font follows the font name and is separated by = (equals sign); otherwise, in a font set the tag is separated by a colon. The colon is required whether a tag is specified or not. A font entry uses the following syntax to specify a single font:</p>

<pre><i>font_name</i> [ '=' <i>tag</i> ]</pre>
<p>For example, the following entry specifies a 10 point Times Italic font without a font list entry tag;</p>

<pre>*fontList:  -Adobe-Times-Medium-I-Normal--10*</pre>
<p>A font entry containing a font set is similar, except a semicolon separates multiple font names and the specification ends with a colon followed by an optional tag:</p>

<pre><i>font_name</i> [ ';' <i>font_name</i> ]+ ':' [ <i>tag</i> ]</pre>
<p>A <i>font_name</i> is an X Logical Font Description (XLFD) string and <i>tag</i> is any set of characters from ISO646IRV except space, comma, colon, equal sign and semicolon. Following is an example of a font set entry. It consists of three fonts (except for charsets), and an explicit font list entry tag.</p>

<pre>*fontList: -Adobe-Courier-Bold-R-Normal--25-180-100-100-M-150;-JIS-Fixed-Medium-R-Normal--26-180-100-100-C-240;-JIS-Fixed-Medium-R-Normal--26-180-100-100-C-120:MY_TAG</pre>
<p>Note that the <b>XmRenderTable</b> is another data type that can be used for font lists. Refer to the <b><a href="/docs/linux/man/3-xmrendertable/">XmRenderTable</a></b>(3) for details.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfontlistadd/">XmFontListAdd</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistappendentry/">XmFontListAppendEntry</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistcopy/">XmFontListCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistcreate/">XmFontListCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrycreate/">XmFontListEntryCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentryfree/">XmFontListEntryFree</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrygetfont/">XmFontListEntryGetFont</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentrygettag/">XmFontListEntryGetTag</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistentryload/">XmFontListEntryLoad</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistfree/">XmFontListFree</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistfreefontcontext/">XmFontListFreeFontContext</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistgetnextfont/">XmFontListGetNextFont</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistinitfontcontext/">XmFontListInitFontContext</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistnextentry/">XmFontListNextEntry</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistremoveentry/">XmFontListRemoveEntry</a></b>(3), <b><a href="/docs/linux/man/3-xmrendertable/">XmRenderTable</a></b>(3), and <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3).</p>
