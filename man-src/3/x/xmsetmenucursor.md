---
title: "xmsetmenucursor(3)"
name: "xmsetmenucursor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmsetmenucursor/"
description: "XmSetMenuCursor – A function that modifies the menu cursor for a client \"XmSetMenuCursor\""
---

<p><b>XmSetMenuCursor</b> – A function that modifies the menu cursor for a client &quot;XmSetMenuCursor&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmSetMenuCursor(
Display * display,
Cursor cursorId);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmSetMenuCursor</b> programmatically modifies the menu cursor for a client; after the cursor has been created by the client, this function registers the cursor with the menu system. After calling this function, the specified cursor is displayed whenever this client displays a Motif menu on the indicated display. The client can then specify different cursors on different displays.</p>
<p>This function sets the menu cursor for all screens on the display. <b>XmSetMenuCursor</b> is obsolete and exists for compatibility with previous releases. Instead of using this function, provide initial values or call <b>XtSetValues</b> for the XmScreen resource <b>XmNmenuCursor</b>.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the display to which the cursor is to be associated</dd> 
<dt><i>cursorId</i></dt> 
<dd>Specifies the <b>X</b> cursor ID</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
