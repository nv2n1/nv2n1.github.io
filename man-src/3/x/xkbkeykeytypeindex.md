---
title: "XkbKeyKeyTypeIndex(3)"
name: "xkbkeykeytypeindex"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbkeykeytypeindex/"
description: "XkbKeyKeyTypeIndex – Obtain the index of a key type or the pointer to a key type"
---

<p>XkbKeyKeyTypeIndex – Obtain the index of a key type or the pointer to a key type</p> <h2>SYNOPSIS</h2>
<pre><code>int XkbKeyKeyTypeIndex (XkbDescPtr xkb, KeyCode keycode, int group);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>xkb</i></dt> 
<dd>Xkb description of interest</dd> 
<dt><i>keycode</i></dt> 
<dd>keycode of interest</dd> 
<dt><i>group</i></dt> 
<dd>group index</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbKeyKeyTypeIndex</i> computes an index into the <i>types</i> vector of the client map in <i>xkb</i> from the given <i>keycode</i> and <i>group</i> index.</p>
