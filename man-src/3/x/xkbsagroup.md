---
title: "xkbsagroup(3)"
name: "xkbsagroup"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbsagroup/"
description: "XkbSAGroup – Returns the group_XXX field of act converted to a signed int"
---

<p>XkbSAGroup – Returns the group_XXX field of act converted to a signed int</p> <h2>SYNOPSIS</h2>
<pre><code>int XkbSAGroup (XkbAction act);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>act</i></dt> 
<dd>action from which to extract group</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbSAGroup</i> returns the <i>group_XXX</i> field of <i>act</i> converted to a signed int.</p> <h2>STRUCTURE</h2>
<p>Actions associated with the XkbGroupAction structure change the current group state when keys are pressed and released:</p>
<pre>    typedef struct _XkbGroupAction {
        unsigned char    type;       /* XkbSA_{Set|Latch|Lock}Group */
        unsigned char    flags;      /* with type, controls the effect on groups */
        char             group_XXX;  /* represents a group index or delta */
    } XkbGroupAction;
</pre> <h2>WARNING</h2>
<p>This manpage seems to be incomplete</p>
