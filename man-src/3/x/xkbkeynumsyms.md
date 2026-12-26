---
title: "xkbkeynumsyms(3)"
name: "xkbkeynumsyms"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbkeynumsyms/"
description: "XkbKeyNumSyms – Returns the total number of keysyms for the key corresponding to keycode"
---

<p>XkbKeyNumSyms – Returns the total number of keysyms for the key corresponding to <i>keycode</i></p> <h2>SYNOPSIS</h2>
<pre><code>int XkbKeyNumSyms (XkbDescPtr xkb,
    KeyCode keycode);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>xkb</i></dt> 
<dd>Xkb description of interest</dd> 
<dt><i>keycode</i></dt> 
<dd>keycode of interest</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The key width and number of groups associated with a key are used to form a small two-dimensional array of KeySyms for a key. This array may be different sizes for different keys. The array for a single key is stored as a linear list, in row-major order. The arrays for all of the keys are stored in the <i>syms</i> field of the client map. There is one row for each group associated with a key and one column for each level. The index corresponding to a given group and shift level is computed as:</p>
<pre>     idx = group_index * key_width + shift_level
</pre>
<p>The <i>offset</i> field of the <i>key_sym_map</i> entry for a key is used to access the beginning of the array.</p>
<p><i>XkbKeyNumSyms</i> returns the total number of keysyms for the key corresponding to <i>keycode.</i></p>
