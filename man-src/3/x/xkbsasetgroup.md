---
title: "xkbsasetgroup(3)"
name: "xkbsasetgroup"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbsasetgroup/"
description: "XkbSASetGroup – Sets the group_XXX field of act from the group index grp"
---

<p>XkbSASetGroup – Sets the group_XXX field of act from the group index grp</p> <h2>SYNOPSIS</h2>
<pre><code>void XkbSASetGroup (XkbAction act,
    int grp);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>act</i></dt> 
<dd>action from which to set group</dd> 
<dt><i>grp</i></dt> 
<dd>group index to set in group_XXX</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbSASetGroup</i> sets the <i>group_XXX</i> field of <i>act</i> from the group index <i>grp.</i></p> <h2>STRUCTURE</h2>
<p>Actions associated with the XkbGroupAction structure change the current group state when keys are pressed and released:</p>

<pre>    typedef struct _XkbGroupAction {
        unsigned char    type;       /* XkbSA_{Set|Latch|Lock}Group */
        unsigned char    flags;      /* with type, controls the effect on groups */
        char             group_XXX;  /* represents a group index or delta */
    } XkbGroupAction;
</pre> <h2>WARNING</h2>
<p>This manpage seems to be incomplete</p>
