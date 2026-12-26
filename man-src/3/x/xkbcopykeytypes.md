---
title: "xkbcopykeytypes(3)"
name: "xkbcopykeytypes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbcopykeytypes/"
description: "XkbCopyKeyTypes – Copy more than one XkbKeyTypeRec structure"
---

<p>XkbCopyKeyTypes – Copy more than one XkbKeyTypeRec structure</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbCopyKeyTypes (XkbKeyTypePtr
    from, XkbKeyTypePtr into, int
    num_types);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>from</i></dt> 
<dd>pointer to array of XkbKeyTypeRecs to copy</dd> 
<dt><i>into</i></dt> 
<dd>pointer to array of XkbKeyTypeRecs to change</dd> 
<dt><i>num_types</i></dt> 
<dd>number of types to copy</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbCopyKeyTypes</i> copies <i>num_types</i> XkbKeyTypeRec structures from the array specified by <i>from</i> into the array specified by <i>into.</i> It is intended for copying between, rather than within, keyboard descriptions, so it doesn't check for overlaps. The same rules that apply to the <i>from</i> and <i>into</i> parameters in <i>XkbCopyKeyType</i> apply to each entry of the <i>from</i> and <i>into</i> arrays of <i>XkbCopyKeyTypes.</i> If any allocation errors occur while copying <i>from</i> to <i>into, XkbCopyKeyTypes</i> returns BadAlloc. Otherwise, <i>XkbCopyKeyTypes</i> copies <i>from</i> to <i>into</i> and returns Success.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>Success</dt> 
<dd>The XkbCopyKeyTypes function returns Success when there are no allocation errors.</dd>
</dl> <h2>STRUCTURES</h2>
<p>Key types are used to determine the shift level of a key given the current state of the keyboard. The set of all possible key types for the Xkb keyboard description are held in the <i>types</i> field of the client map, whose total size is stored in <i>size_types,</i> and whose total number of valid entries is stored in <i>num_types.</i> Key types are defined using the following structure:</p>
<pre>typedef struct {                   /* Key Type */
    XkbModsRec        mods;        /* modifiers used to compute shift level */
    unsigned char     num_levels;  /* total # shift levels, do not modify directly */
    unsigned char     map_count;   /* # entries in map, preserve (if non-NULL) */
    XkbKTMapEntryPtr  map;         /* vector of modifiers for each shift level */
    XkbModsPtr        preserve;    /* mods to preserve for corresponding map entry */
    Atom              name;        /* name of key type */
    Atom *            level_names; /* array of names of each shift level */
} XkbKeyTypeRec, *XkbKeyTypePtr;</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbcopykeytype/">XkbCopyKeyType</a></b>(3)</p>
