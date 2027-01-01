---
title: "gd_nfragments(3)"
name: "gd_nfragments"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_nfragments/"
description: "gd_nfragments – retrieve the number of format specification fragments in a dirfile"
---

<p>gd_nfragments – retrieve the number of format specification fragments in a dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_nfragments(const DIRFILE *dirfile);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_nfragments</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and returns the total number of parsed format specification fragments in the database.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_nfragments</b>() returns the total number of format specification fragments which are present in the dirfile.</p>
<p>On error, this function return zero and store a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_nfragments</b>() function appeared in GetData-0.4.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_nfragments</b>().</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <b>gd_fragmentname</b>(3), <b>gd_include</b>(3), <b>gd_open</b>(3), <b>gd_parent_fragment</b>(3)</p>
