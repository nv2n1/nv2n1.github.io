---
title: "gd_parent_fragment(3)"
name: "gd_parent_fragment"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_parent_fragment/"
description: "gd_parent_fragment – retrieve the parent fragment of a fragment in a Dirfile"
---

<p>gd_parent_fragment – retrieve the parent fragment of a fragment in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_parent_fragment(DIRFILE *dirfile, int fragment_index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_parent_fragment</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and returns the index of the fragment which contains the <b>INCLUDE</b> directive for the fragment indexed by <i>fragment_index</i>.</p>
<p>Since the primary format specification fragment is not included in any other fragment, passing zero for <i>fragment_index</i> will result in an error.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_parent_fragment</b>() returns the index of the specified fragment's parent. On error, <b>gd_parent_fragment</b>() returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied index was out of range, or was equal to zero.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_parent_fragment</b>() function appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_parent_fragment</b>().</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <b>gd_include</b>(3), <b>gd_open</b>(3), <b>gd_fragmentname</b>(3), <b>gd_nfragments</b>(3)</p>
