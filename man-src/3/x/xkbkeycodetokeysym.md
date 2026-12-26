---
title: "xkbkeycodetokeysym(3)"
name: "xkbkeycodetokeysym"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbkeycodetokeysym/"
description: "XkbKeycodeToKeysym – Finds the keysym bound to a particular key at a specified group and shift level"
---

<p>XkbKeycodeToKeysym – Finds the keysym bound to a particular key at a specified group and shift level</p> <h2>SYNOPSIS</h2>
<pre><code>KeySym XkbKeycodeToKeysym (Display
    *dpy, KeyCode kc, unsigned int
    group, unsigned int level);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to X server</dd> 
<dt><i>kc</i></dt> 
<dd>key of interest</dd> 
<dt><i>group</i></dt> 
<dd>group of interest</dd> 
<dt><i>level</i></dt> 
<dd>shift level of interest</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbKeycodeToKeysym</i> returns the keysym bound to a particular group and shift level for a particular key on the core keyboard. If <i>kc</i> is not a legal keycode for the core keyboard, or if <i>group</i> or <i>level</i> are out of range for the specified key, <i>XkbKeycodeToKeysym</i> returns NoSymbol.</p>
