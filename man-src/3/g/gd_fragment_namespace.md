---
title: "gd_fragment_namespace(3)"
name: "gd_fragment_namespace"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_fragment_namespace/"
description: "gd_fragment_namespace – report or change the root namespace of a fragment of a dirfile database"
---

<p>gd_fragment_namespace – report or change the root namespace of a fragment of a dirfile database</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
const char *gd_fragment_namespace(DIRFILE *dirfile, int fragment_index, char *new_namespace);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_fragment_namespace</b>() function can be used to update and/or query the root namespace of a fragment in the <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i>.</p>
<p>If <i>new_namespace</i> is NULL, then the current root namespace of the fragment indexed by <i>fragment_index</i> is returned. If <i>new_namespace</i> is non-NULL, then the root namespace is first changed to the string provided before being reported. The new namespace may optionally contain a single, trailing dot (<b>.</b>). To remove an existing root namespace, pass a pointer to the empty string (<b>&quot;&quot;</b>) as <i>new_namespace</i>.</p>
<p>The root namespace of the root format file (the one indexed by <i>fragment_index</i>=0) may not be changed. It is always the empty string.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_fragment_namespace</b>() returns a non-NULL pointer to a read-only string containing the current root namespace of the fragment specified. This will be a copy of the string <i>new_namespace</i>, if that parameter was non-NULL. If the fragment's root namespace is empty, a pointer to the empty string (<b>&quot;&quot;</b>) will be returned.</p>
<p>On error, this function returns NULL and sets the dirfile error to a non-zero error value. Possible dirfile error values are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>A memory allocation error occurred.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The supplied <i>new_fragment</i> was not a valid namespace.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied index was out of range. This error will also be returned if an attempt is made to change the root namespace of the root format file (<i>fragment_index</i> zero).</dd> 
<dt><b>GD_E_DUPLICATE</b></dt> 
<dd>Attempting to change the root namespace resulted in a duplicated field definition.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The protection level of the specified fragment prohibits metadata changes.</dd>
</dl>
<p>The dirfile error may be retrieved by calling <b>gd_error</b>(3). A descriptive error string for the last error encountered can be obtained from a call to <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_fragment_namespace</b>() function appeared in GetData-0.10.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_alter_affixes</b>(3), <b>gd_include_ns</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
