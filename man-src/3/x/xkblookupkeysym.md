---
title: "xkblookupkeysym(3)"
name: "xkblookupkeysym"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkblookupkeysym/"
description: "XkbLookupKeySym – Find the symbol associated with a key for a particular state"
---

<p>XkbLookupKeySym – Find the symbol associated with a key for a particular state</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbLookupKeySym (Display *dpy,
    KeyCode key, unsigned int state,
    unsigned int *mods_rtrn, KeySym
    *sym_rtrn);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to X server</dd> 
<dt><i>key</i></dt> 
<dd>key for which symbols are to be found</dd> 
<dt><i>state</i></dt> 
<dd>state for which symbol should be found</dd> 
<dt><i>mods_rtrn</i></dt> 
<dd>backfilled with consumed modifiers</dd> 
<dt><i>sym_rtrn</i></dt> 
<dd>backfilled with symbol associated with key + state</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbLookupKeySym</i> is the equivalent of the core <i>XLookupKeySym</i> function. For the core keyboard, given a keycode <i>key</i> and an Xkb state <i>state, XkbLookupKeySym</i> returns the symbol associated with the key in <i>sym_rtrn</i> and the list of modifiers that should still be applied in <i>mods_rtrn.</i> The <i>state</i> parameter is the state from a KeyPress or KeyRelease event. <i>XkbLookupKeySym</i> returns True if it succeeds.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xlookupkeysym/">XLookupKeySym</a></b>(3)</p>
