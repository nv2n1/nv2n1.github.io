---
title: "mrmfetchbitmapliteral(3)"
name: "mrmfetchbitmapliteral"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrmfetchbitmapliteral/"
description: "MrmFetchBitmapLiteral – Fetches a bitmap literal from a hierarchy \"MrmFetchBitmapLiteral\" \"uil functions\" \"MrmFetchBitmapLiteral\""
---

<p><b>MrmFetchBitmapLiteral</b> – Fetches a bitmap literal from a hierarchy &quot;MrmFetchBitmapLiteral&quot; &quot;uil functions&quot; &quot;MrmFetchBitmapLiteral&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Mrm/MrmPublic.h&gt;
Cardinal MrmFetchBitmapLiteral(
MrmHierarchy hierarchy_id,
String index,
Screen *screen,
Display *display,
Pixmap *pixmap_return,
Dimension *width,
Dimension *height);</code></pre><p>"MRM function" "MrmFetchBitmapLiteral" "MrmFetchBitmapLiteral" "definition"</p><h2>DESCRIPTION</h2>
<p>&quot;MrmFetchBitmapLiteral&quot; &quot;description&quot;</p>
<p>The <b>MrmFetchBitmapLiteral</b> function fetches a bitmap literal from an MRM hierarchy, and converts the bitmap literal to an X pixmap of depth 1. The function returns this pixmap and its width and height.</p>
<dl> 
<dt><i>hierarchy_id</i></dt> 
<dd>Specifies the ID of the UID hierarchy that contains the specified icon literal. The value of <i>hierarchy_id</i> was returned in a previous call to <b>MrmOpenHierarchyPerDisplay</b>.</dd> 
<dt><i>index</i></dt> 
<dd>Specifies the UIL name of the bitmap literal to fetch.</dd> 
<dt><i>screen</i></dt> 
<dd>Specifies the screen used for the pixmap. The <i>screen</i> argument specifies a pointer to the Xlib structure <b>Screen</b> which contains the information about that screen and is linked to the <b>Display</b> structure. For more information on the <b>Display</b> and <b>Screen</b> structures, see the Xlib function <b>XOpenDisplay</b> and the associated screen information macros.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the display used for the pixmap. The <i>display</i> argument specifies the connection to the X server. For more information on the <b>Display</b> structure, see the Xlib function <b>XOpenDisplay</b>.</dd> 
<dt><i>pixmap_return</i></dt> 
<dd>Returns the resulting X pixmap value. The function allocates space for this pixmap. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmDestroyPixmap</b>.</dd> 
<dt><i>width</i></dt> 
<dd>Specifies a pointer to the width of the pixmap.</dd> 
<dt><i>height</i></dt> 
<dd>Specifies a pointer to the height of the pixmap.</dd>
</dl> <h2>RETURN</h2>
<p>&quot;MrmSUCCESS&quot; &quot;MrmBAD_HIERARCHY&quot; &quot;MrmNOT_FOUND&quot; &quot;MrmFAILURE&quot;</p>
<p>This function returns one of the following status return constants:</p>
<dl> 
<dt><b>MrmSUCCESS</b></dt> 
<dd>The function executed successfully.</dd> 
<dt><b>MrmBAD_HIERARCHY</b></dt> 
<dd>The hierarchy ID was invalid.</dd> 
<dt><b>MrmNOT_FOUND</b></dt> 
<dd>The bitmap literal was not found in the hierarchy.</dd> 
<dt><b>MrmWRONG_TYPE</b></dt> 
<dd>The caller tried to fetch a literal of a type not supported by this function.</dd> 
<dt><b>MrmFAILURE</b></dt> 
<dd>The function failed.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-mrmfetchiconliteral/">MrmFetchIconLiteral</a></b>(3), <b><a href="/docs/linux/man/3-mrmfetchliteral/">MrmFetchLiteral</a></b>(3), and <b><a href="/docs/linux/man/3-xopendisplay/">XOpenDisplay</a></b>(3).</p>
