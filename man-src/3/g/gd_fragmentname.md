---
title: "gd_fragmentname(3)"
name: "gd_fragmentname"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_fragmentname/"
description: "gd_fragmentname – retrieve a Dirfile format specification fragment name"
---

<p>gd_fragmentname – retrieve a Dirfile format specification fragment name</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
const char* gd_fragmentname(const DIRFILE *dirfile, int index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_fragmentname</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and returns the filename of the format specification fragment indexed by the non-negative <i>index</i>.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
<p>The fragment with <i>index</i> equal to zero is always the primary fragment for the database (the file called <b>format</b> in the root dirfile directory). The largest valid value of <i>index</i> is one less than the total number of fragments, which may be obtained from a call to <b>gd_nfragments</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_fragmentname</b>() returns a pointer to a read-only character string containing the file name of the specified fragment.</p>
<p>On error, this function returns NULL and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied index was out of range.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_fragmentname</b>() function appeared in GetData-0.4.0.</p>
<p>In GetData-0.7.0 this function was renamed to <b>gd_fragmentname</b>().</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_include</b>(3), <b>gd_nfragments</b>(3), <b>gd_open</b>(3), <b>gd_parent_fragment</b>(3)</p>
