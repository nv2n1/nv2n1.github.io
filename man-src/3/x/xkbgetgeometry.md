---
title: "xkbgetgeometry(3)"
name: "xkbgetgeometry"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetgeometry/"
description: "XkbGetGeometry – Loads a keyboard geometry if you already have the keyboard description"
---

<p>XkbGetGeometry – Loads a keyboard geometry if you already have the keyboard description</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbGetGeometry (Display
    *dpy, XkbDescPtr xkb);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to the X server</dd> 
<dt><i>xkb</i></dt> 
<dd>keyboard description that contains the ID for the keyboard and into which the geometry should be loaded</dd>
</dl> <h2>DESCRIPTION</h2>
<p>You can load a keyboard geometry as part of the keyboard description returned by <i>XkbGetKeyboard.</i> However, if a keyboard description has been previously loaded, you can instead obtain the geometry by calling the <i>XkbGetGeometry.</i> In this case, the geometry returned is the one associated with the keyboard whose device ID is contained in the keyboard description.</p>
<p><i>XkbGetGeometry</i> can return BadValue, BadImplementation, BadName, BadAlloc, or BadLength errors or Success if it succeeds.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadImplementation</b></dt> 
<dd>Invalid reply from server</dd> 
<dt><b>BadLength</b></dt> 
<dd>The length of a request is shorter or longer than that required to minimally contain the arguments</dd> 
<dt><b>BadName</b></dt> 
<dd>A font or color of the specified name does not exist</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbgetkeyboard/">XkbGetKeyboard</a></b>(3)</p>
