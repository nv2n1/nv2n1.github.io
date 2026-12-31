---
title: "xmstringunparse(3)"
name: "xmstringunparse"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringunparse/"
description: "XmStringUnparse – A compound string function that unparses text \"XmStringUnparse\""
---

<p><b>XmStringUnparse</b> – A compound string function that unparses text &quot;XmStringUnparse&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XtPointer XmStringUnparse(
XmString string,
XmStringTag tag,
XmTextType tag_type,
XmTextType output_type,
XmParseTable parse_table,
Cardinal parse_count,
XmParseModel parse_model);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringUnparse</b> looks in the input <i>string</i> for text segments that are tagged with locale or charset tags that match <i>tag</i>. The <i>tag_type</i> parameter specifies whether the tag is a locale or charset type. If <i>tag</i> has a value of NULL, all the segments are matched. When a text segment is found with a matching tag, it is added to the end of a resulting string. The characters in the resulting string are of type <i>output_type</i>.</p>
<p><b>XmStringUnparse</b> also checks <i>string</i> for components that match components in <i>parse_table</i>, and also to see if the component matches the condition specified by <i>parse_model</i>. If the string component matches in both checks, then the associated character is added to the end of the resulting string.</p>
<dl> 
<dt><i>string</i></dt> 
<dd>Specifies the <b>XmString</b> to be converted.</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies the tag to be used in matching with text segments. Only text segments that match <i>tag</i> will be included in the resulting string. If <i>tag</i> has a value of NULL, all segments are considered as matches, and <i>tag_type</i> is ignored.</dd> 
<dt><i>tag_type</i></dt> 
<dd>Specifies the type of tag to be searched for, including <b>XmMULTIBYTE_TEXT</b>, <b>XmWIDECHAR_TEXT</b>, and <b>XmCHARSET_TEXT</b>.</dd> 
<dt><i>output_type</i></dt> 
<dd>Specifies the type of text to be returned in the string, including <b>XmMULTIBYTE_TEXT</b>, <b>XmWIDECHAR_TEXT</b>, and <b>XmCHARSET_TEXT</b>.</dd> 
<dt><i>parse_table</i></dt> 
<dd>Specifies the parse table to be used in scanning for compound string components to be converted to other characters.</dd> 
<dt><i>parse_count</i></dt> 
<dd>Specifies how many entries are in <i>parse_table</i>.</dd> 
<dt><i>parse_model</i></dt> 
<dd>Specifies which non-text components to be considered in matching in <i>parse_table</i>. These include:</dd>
</dl> <dl> 
<dt><b>XmOUTPUT_ALL</b></dt> 
<dd>Puts out all matching components.</dd> 
<dt><b>XmOUTPUT_BETWEEN</b></dt> 
<dd>Puts out only those matching components that are between two matching text components.</dd> 
<dt><b>XmOUTPUT_BEGINNING</b></dt> 
<dd>Puts out only those matching components that are at the beginning of a matching text component.</dd> 
<dt><b>XmOUTPUT_END</b></dt> 
<dd>Puts out only those matching components that are at the end of a matching text component.</dd> 
<dt><b>XmOUTPUT_BOTH</b></dt> 
<dd>Puts out only those matching components that are at the beginning or end of a matching text component.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a newly allocated string containing characters of a type determined by <i>output_type</i>. The application is responsible for managing this allocated space. The application can recover this allocated space by calling <b>XtFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3), <b><a href="/docs/linux/man/3-xmparsetable/">XmParseTable</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemapping/">XmParseMapping</a></b>(3).</p>
