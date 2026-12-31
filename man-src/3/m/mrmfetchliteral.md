---
title: "mrmfetchliteral(3)"
name: "mrmfetchliteral"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrmfetchliteral/"
description: "MrmFetchLiteral – Fetches a literal from a UID file \"MrmFetchLiteral\" \"uil functions\" \"MrmFetchLiteral\""
---

<p><b>MrmFetchLiteral</b> – Fetches a literal from a UID file &quot;MrmFetchLiteral&quot; &quot;uil functions&quot; &quot;MrmFetchLiteral&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Mrm/MrmPublic.h&gt;
Cardinal MrmFetchLiteral(
MrmHierarchy hierarchy_id,
String index,
Display *display,
XtPointer *value,
MrmCode *type);</code></pre><p>"MRM function" "MrmFetchLiteral" "MrmFetchLiteral" "definition"</p><h2>DESCRIPTION</h2>
<p>The <b>MrmFetchLiteral</b> function &quot;MrmFetchLiteral&quot; &quot;description&quot; reads and returns the value and type of a literal (named value) that is stored as a public resource in a single UID file. This function returns a pointer to the value of the literal. For example, an integer is always returned as a pointer to an integer, and a string is always returned as a pointer to a string.</p>
<p>Applications should not use <b>MrmFetchLiteral</b> for fetching icon or color literals. If this is attempted, <b>MrmFetchLiteral</b> returns an error.</p>
<dl> 
<dt><i>hierarchy_id</i></dt> 
<dd>Specifies the ID of the UID hierarchy that contains the specified literal. The value of <i>hierarchy_id</i> was returned in a previous call to <b>MrmOpenHierarchyPerDisplay</b>.</dd> 
<dt><i>index</i></dt> 
<dd>Specifies the UIL name of the literal (pixmap) to fetch. You must define this name in UIL as an exported value.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the display used for the pixmap. The <i>display</i> argument specifies the connection to the X server. For more information on the <b>Display</b> structure, see the Xlib function <b>XOpenDisplay</b>.</dd> 
<dt><i>value</i></dt> 
<dd>Returns the ID of the named literal's value. The function allocates space for the returned value. The application is responsible for managing the allocated space by calling the appropriate deallocation function. For example, if the returned ID symbolizes a pixmap, then the application can recover the allocated space by calling <b>XmDestroyPixmap</b>.</dd> 
<dt><i>type</i></dt> 
<dd>Returns the named literal's data type. Types are defined in the include file <b>Mrm/MrmPublic.h</b>.</dd>
</dl> <h2>RETURN</h2>
<p>&quot;MrmSUCCESS&quot; &quot;MrmBAD_HIERARCHY&quot; &quot;MrmNOT_FOUND&quot; &quot;MrmFAILURE&quot;</p>
<p>This function returns one of the following status return constants:</p>
<dl> 
<dt><b>MrmSUCCESS</b></dt> 
<dd>The function executed successfully.</dd> 
<dt><b>MrmBAD_HIERARCHY</b></dt> 
<dd>The hierarchy ID was invalid.</dd> 
<dt><b>MrmNOT_FOUND</b></dt> 
<dd>The literal was not found in the UIL file.</dd> 
<dt><b>MrmWRONG_TYPE</b></dt> 
<dd>The caller tried to fetch a literal of a type not supported by this function.</dd> 
<dt><b>MrmFAILURE</b></dt> 
<dd>The function failed.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-mrmfetchbitmapliteral/">MrmFetchBitmapLiteral</a></b>(3), <b><a href="/docs/linux/man/3-mrmopenhierarchyperdisplay/">MrmOpenHierarchyPerDisplay</a></b>(3), <b><a href="/docs/linux/man/3-mrmfetchiconliteral/">MrmFetchIconLiteral</a></b>(3), <b><a href="/docs/linux/man/3-mrmfetchcolorliteral/">MrmFetchColorLiteral</a></b>(3), and <b><a href="/docs/linux/man/3-xopendisplay/">XOpenDisplay</a></b>(3).</p>
