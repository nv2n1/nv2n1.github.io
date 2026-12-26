---
title: "xkbgetkeysyms(3)"
name: "xkbgetkeysyms"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetkeysyms/"
description: "XkbGetKeySyms – Obtain the symbols for a subset of the keys in a keyboard description"
---

<p>XkbGetKeySyms – Obtain the symbols for a subset of the keys in a keyboard description</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbGetKeySyms (Display *dpy,
    unsigned int first, unsigned int
    num, XkbDescPtr xkb);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to X server</dd> 
<dt><i>first</i></dt> 
<dd>keycode of first key to get</dd> 
<dt><i>num</i></dt> 
<dd>number of keycodes for which syms desired</dd> 
<dt><i>xkb</i></dt> 
<dd>Xkb description to be updated</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbGetKeySyms</i> sends a request to the server to obtain the set of keysyms bound to <i>num</i> keys starting with the key whose keycode is <i>first.</i> It waits for a reply and returns the keysyms in the <i>map.syms</i> field of <i>xkb.</i> If successful, <i>XkbGetKeySyms</i> returns Success. The <i>xkb</i> parameter must be a pointer to a valid Xkb keyboard description.</p>
<p>If the client <i>map</i> in the xkb parameter has not been allocated, <i>XkbGetKeySyms</i> allocates and initializes it before obtaining the symbols.</p>
<p>If a compatible version of Xkb is not available in the server or the Xkb extension has not been properly initialized, <i>XkbGetKeySyms</i> returns BadAccess. If <i>num</i> is less than 1 or greater than XkbMaxKeyCount, <i>XkbGetKeySyms</i> returns BadValue. If any allocation errors occur, <i>XkbGetKeySyms</i> returns BadAlloc.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>Success</dt> 
<dd>The <i>XkbGetKeySyms</i> function returns Success if it gets a reply to a request to the server to obtain the set of keysyms bound to <i>num</i> keys starting with the key whose keycode is <i>first.</i></dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>The Xkb extension has not been properly initialized</dd> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl>
