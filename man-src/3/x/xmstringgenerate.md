---
title: "xmstringgenerate(3)"
name: "xmstringgenerate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringgenerate/"
description: "XmStringGenerate – A convenience function that generates a compound string \"XmStringGenerate\""
---

<p><b>XmStringGenerate</b> – A convenience function that generates a compound string &quot;XmStringGenerate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringGenerate(
XtPointer text,
XmStringTag tag,
XmTextType type,
XmStringTag rendition);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringGenerate</b> calls the <b>XmStringParseText</b> function with a default parse table of entries consisting of '0&amp;', which maps to Separator, and '', which maps to Tab. Matching <b>RENDITION_BEGIN</b> and <b>RENDITION_END</b> components containing <i>rendition</i> are placed around the resulting <b>XmString</b>.</p>
<dl> 
<dt><i>text</i></dt> 
<dd>Specifies a NULL-terminated string containing characters of a type determined by <i>type</i>.</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies the tag to be used in creating the result. The type of tag created (charset or locale) depends on the text type and the value given. If specified value is NULL, and <i>type</i> indicates that a charset tag should be created, then the tag will have the value of <b>XmFONTLIST_DEFAULT_TAG</b>. If <i>tag</i> is NULL, and <i>type</i> indicates a locale tag, then the tag will have the value of <b>_MOTIF_DEFAULT_LOCALE</b>.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies the type of text to be passed in, and the tag type. If a locale tag should be created, then <i>type</i> has a value of either <b>XmMULTIBYTE_TEXT</b> or <b>XmWIDECHAR_TEXT</b>. If a charset should be created, <i>type</i> has a value of <b>XmCHARSET_TEXT</b>.</dd> 
<dt><i>rendition</i></dt> 
<dd>Specifies the rendition tag to be used in an <b>XmSTRING_COMPONENT_RENDITION_BEGIN</b> component which will begin the returned string and in an <b>XmSTRING_COMPONENT_RENDITION_END</b> component which will end it. If <i>rendition</i> is NULL, no rendition tag is placed.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a new compound string. The function will allocate space to hold the returned compound string. When the application no longer needs the returned compound string, the application should call <b>XmStringFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3) and <b><a href="/docs/linux/man/3-xmstringfree/">XmStringFree</a></b>(3).</p>
