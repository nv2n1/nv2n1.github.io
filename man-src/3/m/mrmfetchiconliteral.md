---
title: "mrmfetchiconliteral(3)"
name: "mrmfetchiconliteral"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrmfetchiconliteral/"
description: "MrmFetchIconLiteral – Fetches an icon literal from a hierarchy \"MrmFetchIconLiteral\" \"uil functions\" \"MrmFetchIconLiteral\""
---

<p><b>MrmFetchIconLiteral</b> – Fetches an icon literal from a hierarchy &quot;MrmFetchIconLiteral&quot; &quot;uil functions&quot; &quot;MrmFetchIconLiteral&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Mrm/MrmPublic.h&gt;
Cardinal MrmFetchIconLiteral(
MrmHierarchy hierarchy_id,
String index,
Screen *screen,
Display *display,
Pixel fgpix,
Pixel bgpix,
Pixmap *pixmap);</code></pre><p>"MRM function" "MrmFetchIconLiteral" "MrmFetchIconLiteral" "definition"</p><h2>DESCRIPTION</h2>
<p>The <b>MrmFetchIconLiteral</b> function &quot;MrmFetchIconLiteral&quot; &quot;description&quot; fetches an icon literal from an MRM hierarchy and converts the icon literal to an X pixmap.</p>
<dl> 
<dt><i>hierarchy_id</i></dt> 
<dd>Specifies the ID of the UID hierarchy that contains the specified icon literal. The <i>hierarchy_id</i> was returned in a previous call to <b>MrmOpenHierarchyPerDisplay</b>.</dd> 
<dt><i>index</i></dt> 
<dd>Specifies the UIL name of the icon literal to fetch.</dd> 
<dt><i>screen</i></dt> 
<dd>Specifies the screen used for the pixmap. The <i>screen</i> argument specifies a pointer to the Xlib structure <b>Screen</b>, which contains the information about that screen and is linked to the <b>Display</b> structure. For more information on the <b>Display</b> and <b>Screen</b> structures, see the Xlib function <b>XOpenDisplay</b> and the associated screen information macros.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the display used for the pixmap. The <i>display</i> argument specifies the connection to the X server. For more information on the <b>Display</b> structure, see the Xlib function <b>XOpenDisplay</b>.</dd> 
<dt><i>fgpix</i></dt> 
<dd>Specifies the foreground color for the pixmap.</dd> 
<dt><i>bgpix</i></dt> 
<dd>Specifies the background color for the pixmap.</dd> 
<dt><i>pixmap</i></dt> 
<dd>Returns the resulting X pixmap value. The function allocates space for this pixmap. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmDestroyPixmap</b>.</dd>
</dl> <h2>RETURN</h2>
<p>&quot;MrmSUCCESS&quot; &quot;MrmBAD_HIERARCHY&quot; &quot;MrmNOT_FOUND&quot; &quot;MrmFAILURE&quot;</p>
<p>This function returns one of the following status return constants:</p>
<dl> 
<dt><b>MrmSUCCESS</b></dt> 
<dd>The function executed successfully.</dd> 
<dt><b>MrmBAD_HIERARCHY</b></dt> 
<dd>The hierarchy ID was invalid.</dd> 
<dt><b>MrmNOT_FOUND</b></dt> 
<dd>The icon literal was not found in the hierarchy.</dd> 
<dt><b>MrmWRONG_TYPE</b></dt> 
<dd>The caller tried to fetch a literal of a type not supported by this function.</dd> 
<dt><b>MrmFAILURE</b></dt> 
<dd>The function failed.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-mrmfetchbitmapliteral/">MrmFetchBitmapLiteral</a></b>(3), <b><a href="/docs/linux/man/3-mrmopenhierarchyperdisplay/">MrmOpenHierarchyPerDisplay</a></b>(3), <b><a href="/docs/linux/man/3-mrmfetchliteral/">MrmFetchLiteral</a></b>(3), <b><a href="/docs/linux/man/3-mrmfetchcolorliteral/">MrmFetchColorLiteral</a></b>(3), and <b><a href="/docs/linux/man/3-xopendisplay/">XOpenDisplay</a></b>(3).</p>
