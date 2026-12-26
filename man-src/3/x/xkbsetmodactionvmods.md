---
title: "xkbsetmodactionvmods(3)"
name: "xkbsetmodactionvmods"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbsetmodactionvmods/"
description: "XkbSetModActionVMods – Sets the vmods1 and vmods2 fields of act using the vmods format of an Xkb modifier description"
---

<p>XkbSetModActionVMods – Sets the vmods1 and vmods2 fields of act using the vmods format of an Xkb modifier description</p> <h2>SYNOPSIS</h2>
<pre><code>void XkbSetModActionVMods (XkbAction
    act, unsigned short vmods);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>act</i></dt> 
<dd>action in which to set vmods</dd> 
<dt><i>vmods</i></dt> 
<dd>virtual mods to set</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbSetModActionVMods</i> sets the <i>vmods1</i> and <i>vmods2</i> fields of <i>act</i> using the <i>vmods</i> format of an Xkb modifier description.</p> <h2>NOTES</h2>
<p>Despite the fact that the first parameter of these two macros is of type XkbAction, these macros may be used only with Actions of type XkbModAction and XkbISOAction.</p>
