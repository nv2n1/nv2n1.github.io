---
title: "xkbtranslatekeysym(3)"
name: "xkbtranslatekeysym"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbtranslatekeysym/"
description: "XkbTranslateKeySym – Find the string and symbol associated with a keysym for a given keyboard state"
---

<p>XkbTranslateKeySym – Find the string and symbol associated with a keysym for a given keyboard state</p> <h2>SYNOPSIS</h2>
<pre><code>int XkbTranslateKeySym (Display
    *dpy, KeySym *sym_inout, unsigned
    int mods, char *buf, int
    nbytes, int *extra_rtrn);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to X server</dd> 
<dt><i>sym_inout</i></dt> 
<dd>symbol to be translated; result of translation</dd> 
<dt><i>mods</i></dt> 
<dd>modifiers to apply to sym_inout</dd> 
<dt><i>buf</i></dt> 
<dd>buffer into which returned string is written</dd> 
<dt><i>nbytes</i></dt> 
<dd>size of buffer in bytes</dd> 
<dt><i>extra_rtrn</i></dt> 
<dd>number of bytes overflow</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbTranslateKeySym</i> applies the transformations specified in <i>mods</i> to the symbol specified by <i>sym_inout.</i> It returns in <i>buf</i> the string, if any, associated with the keysym for the current locale. If the transformations in <i>mods</i> changes the keysym, <i>sym_inout</i> is updated accordingly. If the string returned is larger than <i>nbytes,</i> a count of bytes that does not fit into the buffer is returned in <i>extra_rtrn. XkbTranslateKeySym</i> returns the number of bytes it placed into <i>buf.</i></p> <h2>RETURN VALUES</h2>
<dl> 
<dt>buf</dt> 
<dd>Returns the string, if any, associated with the keysym for the current locale.   </dd>
</dl>
