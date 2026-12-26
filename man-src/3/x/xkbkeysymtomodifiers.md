---
title: "xkbkeysymtomodifiers(3)"
name: "xkbkeysymtomodifiers"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbkeysymtomodifiers/"
description: "XkbKeysymToModifiers – Finds the set of modifiers bound to a particular keysym on the core keyboard"
---

<p>XkbKeysymToModifiers – Finds the set of modifiers bound to a particular keysym on the core keyboard</p> <h2>SYNOPSIS</h2>
<pre><code>unsigned int XkbKeysymToModifiers (Display
    *dpy, KeySym ks);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to X server</dd> 
<dt><i>ks</i></dt> 
<dd>keysym of interest</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbKeysymToModifiers</i> finds the set of modifiers currently bound to the keysym <i>ks</i> on the core keyboard. The value returned is the mask of modifiers bound to the keysym <i>ks.</i> If no modifiers are bound to the keysym, <i>XkbKeysymToModifiers</i> returns zero; otherwise, it returns the inclusive OR of zero or more of the following: ShiftMask, ControlMask, LockMask, Mod1Mask, Mod2Mask, Mod3Mask, Mod4Mask, and Mod5Mask.</p>
