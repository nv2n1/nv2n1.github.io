---
title: "xkbmodactionvmods(3)"
name: "xkbmodactionvmods"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbmodactionvmods/"
description: "XkbModActionVMods – Returns the vmods1 and vmods2 fields of act converted to the vmods format of an Xkb modifier description"
---

<p>XkbModActionVMods – Returns the vmods1 and vmods2 fields of act converted to the vmods format of an Xkb modifier description</p> <h2>SYNOPSIS</h2>
<pre><code>unsigned short XkbModActionVMods (XkbAction
    act);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>act</i></dt> 
<dd>action from which to extract virtual mods</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbModActionVMods</i> returns the <i>vmods1</i> and <i>vmods2</i> fields of <i>act</i> converted to the <i>vmods</i> format of an Xkb modifier description.</p>
