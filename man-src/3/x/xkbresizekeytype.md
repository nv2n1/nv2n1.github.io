---
title: "xkbresizekeytype(3)"
name: "xkbresizekeytype"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbresizekeytype/"
description: "XkbResizeKeyType – Change the number of levels in a key type"
---

<p>XkbResizeKeyType – Change the number of levels in a key type</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbResizeKeyType (XkbDescPtr
    xkb, int type_ndx, int
    map_count, Bool want_preserve, int
    new_num_lvls);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>xkb</i></dt> 
<dd>keyboard description containing client map to update</dd> 
<dt><i>type_ndx</i></dt> 
<dd>index in xkb-&gt;map-&gt;types of type to change</dd> 
<dt><i>map_count</i></dt> 
<dd>total # of map entries needed for the type</dd> 
<dt><i>want_preserve</i></dt> 
<dd>True =&gt; list of preserved modifiers is necessary</dd> 
<dt><i>new_num_lvls</i></dt> 
<dd>new max # of levels for type</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbResizeKeyType</i> changes the type specified by <i>xkb-&gt;map-&gt;types[type_ndx],</i> and reallocates the symbols and actions bound to all keys that use the type, if necessary. <i>XkbResizeKeyType</i> updates only the local copy of the types in <i>xkb;</i> to update the server's copy for the physical device, use <i>XkbSetMap</i> or <i>XkbChangeMap</i> after calling <i>XkbResizeKeyType.</i></p>
<p>The <i>map_count</i> parameter specifies the total number of map entries needed for the type, and can be zero or greater. If <i>map_count</i> is zero, <i>XkbResizeKeyType</i> frees the existing <i>map</i> and <i>preserve</i> entries for the type if they exist and sets them to NULL.</p>
<p>The <i>want_preserve</i> parameter specifies whether a <i>preserve</i> list for the key should be created. If <i>want_preserve</i> is True, the <i>preserve</i> list with <i>map_count</i> entries is allocated or reallocated if it already exists. Otherwise, if <i>want_preserve</i> is False, the <i>preserve</i> field is freed if necessary and set to NULL.</p>
<p>The <i>new_num_lvls</i> parameter specifies the new maximum number of shift levels for the type and is used to calculate and resize the symbols and actions bound to all keys that use the type.</p>
<p>If <i>type_ndx</i> does not specify a legal type, <i>new_num_lvls</i> is less than 1, or the <i>map_count</i> is less than zero, <i>XkbResizeKeyType</i> returns BadValue. If <i>XkbResizeKeyType</i> encounters any problems with allocation, it returns BadAlloc. Otherwise, it returns Success.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>Success</dt> 
<dd>The <i>XkbResizeKeyType</i> function returns Success if <i>type_ndx</i> specifies a legal type, <i>new_num_lvls</i> is greater than zero and <i>map_count</i> is positive.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbchangemap/">XkbChangeMap</a></b>(3), <b><a href="/docs/linux/man/3-xkbsetmap/">XkbSetMap</a></b>(3)</p>
