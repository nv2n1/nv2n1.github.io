---
title: "xmstringtableunparse(3)"
name: "xmstringtableunparse"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringtableunparse/"
description: "XmStringTableUnparse – A convenience function that converts a table of compound strings to an array of text \"XmStringTableUnparse\""
---

<p><b>XmStringTableUnparse</b> – A convenience function that converts a table of compound strings to an array of text &quot;XmStringTableUnparse&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XtPointer * XmStringTableUnparse(
XmStringTable table,
Cardinal count,
XmStringTag tag,
XmTextType tag_type,
XmTextType output_type,
XmParseTable parse,
Cardinal parse_count,
XmParseModel parse_model);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringTableUnparse</b> takes an array of compound strings, allocates a string array for the type of characters determined by <i>type</i> with an equal number of slots, calls <b>XmStringUnparse</b> on each compound string in <i>table</i>, and inserts the resulting string in the corresponding slot in the array.</p>
<dl> 
<dt><i>table</i></dt> 
<dd>Specifies an <b>XmStringTable</b> containing the compound string to be converted.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of compound strings in <i>table</i>.</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies the tag to be used in matching with text segments. The two types of tag types are <b>XmFONTLIST_DEFAULT_TAG</b> and <b>_MOTIF_DEFAULT_LOCALE</b>. Only segments tagged with <i>tag</i> will be returned. If <i>tag</i> is NULL, all segments will be matched.</dd> 
<dt><i>tag_type</i></dt> 
<dd>Specifies the type of tag to be searched for. These types include <b>XmMULTIBYTE_TEXT</b>, <b>XmWIDECHAR_TEXT</b>, and <b>XmCHARSET_TEXT</b>.</dd> 
<dt><i>output_type</i></dt> 
<dd>Specifies the type of text to be generated. These types include <b>XmMULTIBYTE_TEXT</b>, <b>XmWIDECHAR_TEXT</b>, and <b>XmCHARSET_TEXT</b>.</dd> 
<dt><i>parse</i></dt> 
<dd>Specifies the parse table to be used.</dd> 
<dt><i>parse_count</i></dt> 
<dd>Specifies the number of items in <i>parse</i>.</dd> 
<dt><i>parse_model</i></dt> 
<dd>Specifies which non-text components to be considered in matching in <i>parse_table</i>. Possible values are:</dd>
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
<p>Returns an allocated array of allocated strings. The application is responsible for managing the allocated space. The application can recover the allocated strings space by calling <b>XtFree</b> <i>count</i> times (that is, one time for each allocated string). The application can then recover the allocated array by calling <b>XtFree</b> on the allocated array itself.</p> <h2>RELATED</h2>
<p><b>XmStringTab.</b></p>
