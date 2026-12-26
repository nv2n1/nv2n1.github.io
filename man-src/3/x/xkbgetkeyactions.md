---
title: "xkbgetkeyactions(3)"
name: "xkbgetkeyactions"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetkeyactions/"
description: "XkbGetKeyActions – Update the actions (the key_acts array) for a subset of the keys in a keyboard description"
---

<p>XkbGetKeyActions – Update the actions (the key_acts array) for a subset of the keys in a keyboard description</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbGetKeyActions (Display
    *dpy, unsigned int first, unsigned
    int num, XkbDescPtr xkb);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to X server</dd> 
<dt><i>first</i></dt> 
<dd>keycode of first key of interest</dd> 
<dt><i>num</i></dt> 
<dd>number of keys desired</dd> 
<dt><i>xkb</i></dt> 
<dd>pointer to keyboard description where result is stored</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbGetKeyActions</i> sends a request to the server to obtain the actions for <i>num</i> keys on the keyboard starting with key <i>first.</i> It waits for a reply and returns the actions in the <i>server-&gt;key_acts</i> field of <i>xkb.</i> If successful, <i>XkbGetKeyActions</i> returns Success. The <i>xkb</i> parameter must be a pointer to a valid Xkb keyboard description.</p>
<p>If the <i>server</i> map, in the <i>xkb</i> parameter, has not been allocated, <i>XkbGetKeyActions</i> allocates and initializes it before obtaining the actions.</p>
<p>If the server does not have a compatible version of Xkb, or the Xkb extension has not been properly initialized, <i>XkbGetKeyActions</i> returns BadAccess. If <i>num</i> is less than 1 or greater than XkbMaxKeyCount, <i>XkbGetKeyActions</i> returns BadValue. If any allocation errors occur, <i>XkbGetKeyActions</i> returns BadAlloc.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>The Xkb extension has not been properly initialized</dd> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl>
