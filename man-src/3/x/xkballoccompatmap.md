---
title: "xkballoccompatmap(3)"
name: "xkballoccompatmap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkballoccompatmap/"
description: "XkbAllocCompatMap – Allocate a new compatibility map if you do not already have one available"
---

<p>XkbAllocCompatMap – Allocate a new compatibility map if you do not already have one available</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbAllocCompatMap (XkbDescPtr
    xkb, unsigned int which, unsigned
    int num_si);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>xkb</i></dt> 
<dd>keyboard description in which to allocate compat map</dd> 
<dt><i>which</i></dt> 
<dd>mask of compatibility map components to allocate</dd> 
<dt><i>num_si</i></dt> 
<dd>number of symbol interpretations to allocate</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>xkb</i> specifies the keyboard description for which compatibility maps are to be allocated. The compatibility map is the <i>compat</i> field in this structure.</p>
<p><i>which</i> specifies the compatibility map components to be allocated (see XkbGetCompatMap). <i>which</i> is an inclusive OR of the bits shown in Table 1.</p>

<table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;">Table 1 Compatibility Map Component Masks</td> </tr> <tr style="border-bottom-style: solid;"> <td>Mask</td> <td>Value</td> <td>Affecting</td> </tr> <tr> <td>XkbSymInterpMask</td> <td>(1&lt;&lt;0)</td> <td>Symbol interpretations</td> </tr> <tr> <td>XkbGroupCompatMask</td> <td>(1&lt;&lt;1)</td> <td>Group maps</td> </tr> <tr> <td>XkbAllCompatMask</td> <td>(0x3)</td> <td>All compatibility map components</td> </tr>
</table>
<p><i>num_si</i> specifies the total number of entries to allocate in the symbol interpretation vector <i>(xkb.compat.sym_interpret).</i></p>
<p><i>XkbAllocCompatMap</i> returns Success if successful, BadMatch if <i>xkb</i> is NULL, or BadAlloc if errors are encountered when attempting to allocate storage.</p> <h2>STRUCTURES</h2>
<pre>    typedef struct {
        KeySym            sym;          /* keysym of interest or NULL */
        unsigned char     flags;        /* XkbSI_AutoRepeat, XkbSI_LockingKey */
        unsigned char     match;        /* specifies how mods is interpreted */
        unsigned char     mods;         /* modifier bits, correspond to eight real modifiers */
        unsigned char     virtual_mod;  /* 1 modifier to add to key virtual mod map */
        XkbAnyAction      act;          /* action to bind to symbol position on key */
    } XkbSymInterpretRec,*XkbSymInterpretPtr;
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadMatch</b></dt> 
<dd>A compatible version of Xkb was not available in the server or an argument has correct type and range, but is otherwise invalid</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbgetcompatmap/">XkbGetCompatMap</a></b>(3)</p> <h2>NOTES</h2>
<p>Note that symbol interpretations in a compatibility map (the <i>sym_interpret</i> vector of XkbSymInterpretRec structures) are also allocated using this same function. To ensure that there is sufficient space in the symbol interpretation vector for entries to be added, use <i>XkbAllocCompatMap</i> specifying <i>which</i> as XkbSymInterpretMask and the number of free symbol interpretations needed in <i>num_si.</i></p>
