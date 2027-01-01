---
title: "gd_fragment_affixes(3)"
name: "gd_fragment_affixes"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_fragment_affixes/"
description: "gd_fragment_affixes – report the field affixes of a fragment of a Dirfile database"
---

<p>gd_fragment_affixes – report the field affixes of a fragment of a Dirfile database</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_fragment_affixes(DIRFILE *dirfile, int fragment_index, char **prefix, char **suffix);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_fragment_affixes</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and returns the field affixes for the fragment indexed by <i>fragment_index</i>. The field prefix and suffix are appended to all field codes found in the specified fragment.</p>
<p>The <i>prefix</i> and <i>suffix</i> parameters point to memory locations in which store the addresses of the returned strings. The returned <i>prefix</i> does NOT contain the root namespace of the fragment. To retreive that, use <b>gd_fragment_namespace</b>(3).</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_fragment_affixes</b>() returns zero. If non-empty, the prefix and suffix are reported in heap-allocated buffers whose addresses are returned in <b>*</b><i>prefix</i> and <b>*</b><i>suffix.</i> By default <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) is used to allocate these buffers, but a different allocator may be specified by calling <b>gd_alloc_funcs</b>(3) before calling this function. The caller is responsible for deallocating the buffers. If the fragment prefix or suffix is the empty string, NULL is returned in the corresponding pointer.</p>
<p>On error, a negative-valued error code is returned. In this case, the values of <b>*</b><i>prefix</i> and <b>*</b><i>suffix</i> are unspecified, but will NOT be pointers to valid allocated memory. Possible returned error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>A memory allocation error occurred.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied index was out of range.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_fragment_affixes</b>() function appeared in GetData-0.8.0.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_alloc_funcs</b>(3), <b>gd_alter_affixes</b>(3), <b>gd_fragment_namespace</b>(3), <b>gd_include_affixes</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
