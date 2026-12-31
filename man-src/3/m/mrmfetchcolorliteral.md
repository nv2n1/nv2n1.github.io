---
title: "mrmfetchcolorliteral(3)"
name: "mrmfetchcolorliteral"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrmfetchcolorliteral/"
description: "MrmFetchColorLiteral – Fetches a named color literal from a UID file \"MrmFetchColorLiteral\" \"uil functions\" \"MrmFetchColorLiteral\" \"uid file\""
---

<p><b>MrmFetchColorLiteral</b> – Fetches a named color literal from a UID file &quot;MrmFetchColorLiteral&quot; &quot;uil functions&quot; &quot;MrmFetchColorLiteral&quot; &quot;uid file&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Mrm/MrmPublic.h&gt;
Cardinal MrmFetchColorLiteral(
MrmHierarchy hierarchy_id,
String index,
Display *display,
Colormap colormap_id,
Pixel *pixel);</code></pre><p>"MRM function" "MrmFetchColorLiteral" "MrmFetchColorLiteral" "definition"</p><h2>DESCRIPTION</h2>
<p>The <b>MrmFetchColorLiteral</b> function &quot;MrmFetchColorLiteral&quot; &quot;description&quot; fetches a named color literal from a UID file, and converts the color literal to a pixel color value.</p>
<dl> 
<dt><i>hierarchy_id</i></dt> 
<dd>Specifies the ID of the UID hierarchy that contains the specified literal. The value of <i>hierarchy_id</i> was returned in a previous call to <b>MrmOpenHierarchyPerDisplay</b>.</dd> 
<dt><i>index</i></dt> 
<dd>Specifies the UIL name of the color literal to fetch. You must define this name in UIL as an exported value.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the display used for the pixmap. The <i>display</i> argument specifies the connection to the X server. For more information on the <b>Display</b> structure, see the Xlib function <b>XOpenDisplay</b>.</dd> 
<dt><i>colormap_id</i></dt> 
<dd>Specifies the ID of the color map. If <i>colormap_id</i> is NULL, the default color map is used.</dd> 
<dt><i>pixel</i></dt> 
<dd>Returns the ID of the color literal.</dd>
</dl> <h2>RETURN</h2>
<p>&quot;MrmSUCCESS&quot; &quot;MrmBAD_HIERARCHY&quot; &quot;MrmNOT_FOUND&quot; &quot;MrmFAILURE&quot;</p>
<p>This function returns one of the following status return constants:</p>
<dl> 
<dt><b>MrmSUCCESS</b></dt> 
<dd>The function executed successfully.</dd> 
<dt><b>MrmBAD_HIERARCHY</b></dt> 
<dd>The hierarchy ID was invalid.</dd> 
<dt><b>MrmNOT_FOUND</b></dt> 
<dd>The color literal was not found in the UIL file.</dd> 
<dt><b>MrmWRONG_TYPE</b></dt> 
<dd>The caller tried to fetch a literal of a type not supported by this function.</dd> 
<dt><b>MrmFAILURE</b></dt> 
<dd>The function failed.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-mrmfetchbitmapliteral/">MrmFetchBitmapLiteral</a></b>(3), <b><a href="/docs/linux/man/3-mrmopenhierarchyperdisplay/">MrmOpenHierarchyPerDisplay</a></b>(3), <b><a href="/docs/linux/man/3-mrmfetchiconliteral/">MrmFetchIconLiteral</a></b>(3), <b><a href="/docs/linux/man/3-mrmfetchliteral/">MrmFetchLiteral</a></b>(3), and <b><a href="/docs/linux/man/3-xopendisplay/">XOpenDisplay</a></b>(3).</p>
