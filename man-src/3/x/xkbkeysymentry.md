---
title: "xkbkeysymentry(3)"
name: "xkbkeysymentry"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbkeysymentry/"
description: "XkbKeySymEntry – Returns the keysym corresponding to shift level shift and group grp from the two-dimensional array of keysyms for the key corresponding to keycode"
---

<p>XkbKeySymEntry – Returns the keysym corresponding to shift level <i>shift</i> and group <i>grp</i> from the two-dimensional array of keysyms for the key corresponding to <i>keycode</i></p> <h2>SYNOPSIS</h2>
<pre><code>KeySym XkbKeySymEntry (XkbDescPtr
    xkb, KeyCode keycode, int
    shift, int grp);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>xkb</i></dt> 
<dd>Xkb description of interest</dd> 
<dt><i>keycode</i></dt> 
<dd>keycode of interest</dd> 
<dt><i>shift</i></dt> 
<dd>shift level of interest</dd> 
<dt><i>grp</i></dt> 
<dd>group of interest</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The key width and number of groups associated with a key are used to form a small two-dimensional array of KeySyms for a key. This array may be different sizes for different keys. The array for a single key is stored as a linear list, in row-major order. The arrays for all of the keys are stored in the <i>syms</i> field of the client map. There is one row for each group associated with a key and one column for each level. The index corresponding to a given group and shift level is computed as:</p>
<pre>     idx = group_index * key_width + shift_level
</pre>
<p>The <i>offset</i> field of the <i>key_sym_map</i> entry for a key is used to access the beginning of the array.</p>
<p><i>XkbKeySymEntry</i> returns the keysym corresponding to shift level <i>shift</i> and group <i>grp</i> from the two-dimensional array of keysyms for the key corresponding to <i>keycode.</i></p>
