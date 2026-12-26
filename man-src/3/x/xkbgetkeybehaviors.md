---
title: "xkbgetkeybehaviors(3)"
name: "xkbgetkeybehaviors"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetkeybehaviors/"
description: "XkbGetKeyBehaviors – Obtain the behaviors (the behaviors array) for a subset of the keys in a keyboard description from the server"
---

<p>XkbGetKeyBehaviors – Obtain the behaviors (the behaviors array) for a subset of the keys in a keyboard description from the server</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbGetKeyBehaviors (Display
    *dpy, unsigned int first, unsigned
    int num, XkbDescPtr xkb);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to server</dd> 
<dt><i>first</i></dt> 
<dd>keycode of first key to get</dd> 
<dt><i>num</i></dt> 
<dd>number of keys for which behaviors are desired</dd> 
<dt><i>xkb</i></dt> 
<dd>Xkb description to contain the result</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbGetKeyBehaviors</i> sends a request to the server to obtain the behaviors for <i>num</i> keys on the keyboard starting with the key whose keycode is <i>first.</i> It waits for a reply and returns the behaviors in the <i>server-&gt;behaviors</i> field of <i>xkb.</i> If successful, <i>XkbGetKeyBehaviors</i> returns Success.</p>
<p>If the <i>server</i> map in the <i>xkb</i> parameter has not been allocated, <i>XkbGetKeyBehaviors</i> allocates and initializes it before obtaining the actions.</p>
<p>If the server does not have a compatible version of Xkb, or the Xkb extension has not been properly initialized, <i>XkbGetKeyBehaviors</i> returns BadAccess. If <i>num</i> is less than 1 or greater than XkbMaxKeyCount, <i>XkbGetKeyBehaviors</i> returns BadValue. If any allocation errors occur, <i>XkbGetKeyBehaviors</i> returns BadAlloc.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>The Xkb extension has not been properly initialized</dd> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl>
