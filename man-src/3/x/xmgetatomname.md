---
title: "xmgetatomname(3)"
name: "xmgetatomname"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgetatomname/"
description: "XmGetAtomName – A function that returns the string representation for an atom \"XmGetAtomName\" \"atoms\""
---

<p><b>XmGetAtomName</b> – A function that returns the string representation for an atom &quot;XmGetAtomName&quot; &quot;atoms&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
#include &lt;Xm/AtomMgr.h&gt;
String XmGetAtomName(
Display * display,
Atom atom);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetAtomName</b> returns the string representation for an atom. It mirrors the <i>Xlib</i> interfaces for atom management but provides client-side caching. When and where caching is provided in <i>Xlib</i>, the routines will become pseudonyms for the <i>Xlib</i> routines.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server</dd> 
<dt><i>atom</i></dt> 
<dd>Specifies the atom for the property name you want returned</dd>
</dl> <h2>RETURN</h2>
<p>Returns a string. The function allocates space to hold the returned string. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XFree</b>.</p>
