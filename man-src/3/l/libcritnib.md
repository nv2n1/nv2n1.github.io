---
title: "libcritnib(3)"
name: "libcritnib"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcritnib/"
description: "libcritnib – an ordered map data structure with lock-free reads"
---

<p>libcritnib – an ordered map data structure with lock-free reads</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;critnib.h&gt;</code></pre><p>Link with -lcritnib.</p><h2>DESCRIPTION</h2> <h3>Functions:</h3>
<dl> 
<dt><b>critnib *critnib_new(void);</b></dt> 
<dd>Creates a new empty critnib structure.</dd> 
<dt><b>void critnib_delete(critnib *</b><i>c</i><b>);</b></dt> 
<dd>Destroys and frees the memory. Note that removed items are reused but won't have their memory freed until this function is called.</dd> 
<dt><b>int critnib_insert(critnib *</b><i>c</i><b>, uintptr_t </b><i>key</i><b>, void *</b><i>value</i><b>, int </b><i>update</i><b>);</b></dt> 
<dd>Adds a key:value pair to the critnib structure. If <i>update</i> is non-zero, an already existing key has its value updated, otherwise the function returns <b>EEXIST</b>. It may return <b>ENOMEM</b> if we're out of memory, or 0 if all went okay.</dd> 
<dt><b>void *critnib_remove(critnib *</b><i>c</i><b>, uintptr_t </b><i>key</i><b>);</b></dt> 
<dd>Removes a given key from the structure. Its associated value is returned, or 0 (NULL) if there was no such key.</dd> 
<dt><b>void *critnib_get(critnib *</b><i>c</i><b>, uintptr_t </b><i>key</i><b>);</b></dt> 
<dd>Obtains a value for a given key, or 0 (NULL) if not present.</dd> 
<dt><b>void *critnib_find_le(critnib *</b><i>c</i><b>, uintptr_t </b><i>key</i><b>);</b></dt> 
<dd>Searches for the largest key not exceeding the argument, and returns its value.</dd> 
<dt><b>int critnib_find(critnib *</b><i>c</i><b>, uintptr_t </b><i>key</i><b>, enum find_dir_t </b><i>dir</i><b>, uintptr_t *</b><i>rkey</i><b>, void **</b><i>rvalue</i><b>);</b></dt> 
<dd>Searches for a key that's smaller (<b>FIND_L</b>), smaller-or-equal (<b>FIND_LE</b>), equal (<b>FIND_EQ</b>), greater-or-equal (<b>FIND_GE</b>), or greater (<b>FIND_G</b>) than the argument. If found, the key and value are assigned to <i>*rkey</i> and <i>*rvalue</i> (which may be null to skip assignment), and 1 is returned.</dd> 
<dt><b>void critnib_iter(critnib *</b><i>c</i><b>, uintptr_t </b><i>min</i><b>, uintptr_t </b><i>max</i><b>, </b><i>func</i><b>, void *</b><i>privdata</i><b>);</b></dt> 
<dd>Walks the structure, visiting all entries whose keys are at least <i>min</i> but no larger than <i>max</i> (give <b>-1</b> for no max), calling <i>func</i> for every entry found. If the <i>func</i> returns a non-zero value, the walk is aborted. <p>The prototype for <i>func</i> should be: <b>int (*</b><i>func</i><b>)(uintptr_t </b><i>key</i><b>, void *</b><i>value</i><b>, void *</b><i>privdata</i><b>);</b> where <i>privdata</i> is an optional value passed to the iterator.</p> <p><b>NB. This version of the library implements the iterator in a crude</b> <b>blocking way, stalling any concurrent writers and iterators. This</b> <b>limitation will be lifted in the future.</b></p> </dd>
</dl>
