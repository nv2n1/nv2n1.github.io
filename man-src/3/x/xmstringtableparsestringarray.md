---
title: "xmstringtableparsestringarray(3)"
name: "xmstringtableparsestringarray"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringtableparsestringarray/"
description: "XmStringTableParseStringArray – A convenience function that converts an array of strings to a compound string table \"XmStringTableParseStringArray\""
---

<p><b>XmStringTableParseStringArray</b> – A convenience function that converts an array of strings to a compound string table &quot;XmStringTableParseStringArray&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmStringTable XmStringTableParseStringArray(
XtPointer *strings,
Cardinal count,
XmStringTag tag,
XmTextType type,
XmParseTable parse,
Cardinal parse_count,
XtPointer call_data);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringTableParseStringArray</b> takes an array of strings, allocates an <b>XmStringTable</b> with an equal number of slots, calls <b>XmStringParseText</b> on each string in <i>strings</i>, and inserts the resulting <b>XmString</b> in the corresponding slot in the <b>XmStringTable</b>.</p>
<dl> 
<dt><i>strings</i></dt> 
<dd>Specifies an array of strings of characters as determined by <i>type</i>.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of strings in <i>strings</i>.</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies the tag to be used in creating the result. The type of tag created (charset or locale) depends on the type of the text and the value given. If the value specified is NULL, and <i>type</i> indicates that a charset tag should be created, then the tag will have the value of <b>XmFONTLIST_DEFAULT_TAG</b>. If <i>type</i> indicates a locale tag, then the tag will have the value of <b>XmFONTLIST_DEFAULT_TAG</b>.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies the type of text to be passed in and the type of tag. If the type is either <b>XmMULTIBYTE_TEXT</b> or <b>XmWIDECHAR_TEXT</b>, a locale tag should be created. If the type is <b>XmCHARSET_TEXT</b>, a charset tag will be created.</dd> 
<dt><i>parse</i></dt> 
<dd>Specifies the parse table to be used.</dd> 
<dt><i>parse_count</i></dt> 
<dd>Specifies the number of entries in the parse table.</dd> 
<dt><i>call_data</i></dt> 
<dd>Specifies data to be passed to the parse procedures.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a new <b>XmStringTable</b>. The function allocates space to hold the <b>XmStringTable</b>. When the application no longer needs the returned <b>XmStringTable</b>, the application should call <b>XmStringFree</b> <i>count</i> times (that is, one time for each returned compound string) and then call <b>XtFree</b> to deallocate the <b>XmStringTable</b> itself.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringfree/">XmStringFree</a></b>(3) and <b><a href="/docs/linux/man/3-xmtablist/">XmTabList</a></b>(3).</p>
