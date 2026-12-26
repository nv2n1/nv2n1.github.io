---
title: "xkbaddsyminterpret(3)"
name: "xkbaddsyminterpret"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbaddsyminterpret/"
description: "XkbAddSymInterpret – Add a symbol interpretation to the list of symbol interpretations in an XkbCompatRec"
---

<p>XkbAddSymInterpret – Add a symbol interpretation to the list of symbol interpretations in an XkbCompatRec</p> <h2>SYNOPSIS</h2>
<pre><code>XkbSymInterpretPtr XkbAddSymInterpret (XkbDescPtr
    xkb, XkbSymInterpretPtr si, Bool
    updateMap, XkbChangesPtr
  changes);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>xkb</i></dt> 
<dd>keyboard description to be updated</dd> 
<dt><i>si</i></dt> 
<dd>symbol interpretation to be added</dd> 
<dt><i>updateMap</i></dt> 
<dd>True=&gt;apply compatibility map to keys</dd> 
<dt><i>changes</i></dt> 
<dd>changes are put here</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbAddSymInterpret</i> adds <i>si</i> to the list of symbol interpretations in <i>xkb.</i> If <i>updateMap</i> is True, it (re)applies the compatibility map to all of the keys on the keyboard. If <i>changes</i> is non-NULL, it reports the parts of the keyboard that were affected (unless <i>updateMap</i> is True, not much changes). <i>XkbAddSymInterpret</i> returns a pointer to the actual new symbol interpretation in the list or NULL if it failed.</p>
