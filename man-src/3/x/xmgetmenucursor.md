---
title: "xmgetmenucursor(3)"
name: "xmgetmenucursor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgetmenucursor/"
description: "XmGetMenuCursor – A function that returns the cursor ID for the current menu cursor \"XmGetMenuCursor\""
---

<p><b>XmGetMenuCursor</b> – A function that returns the cursor ID for the current menu cursor &quot;XmGetMenuCursor&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Cursor XmGetMenuCursor(
Display * display);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetMenuCursor</b> queries the menu cursor currently being used by this client on the specified display and returns the cursor ID. This function returns the menu cursor for the default screen of the display.</p>
<p><b>NOTE:</b> <b>XmGetMenuCursor</b> is obsolete and exists for compatibility with previous releases. Instead of using this function, call <b>XtGetValues</b> for the XmScreen resource <b>XmNmenuCursor</b>.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the display whose menu cursor is to be queried</dd>
</dl> <h2>RETURN</h2>
<p>Returns the cursor ID for the current menu cursor or the value None if a cursor is not yet defined. A cursor will not be defined if the application makes this call before the client has created any menus on the specified display.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
