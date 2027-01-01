---
title: "gd_fragment_index(3)"
name: "gd_fragment_index"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_fragment_index/"
description: "gd_fragment_index – retrieve the fragment containing a Dirfile field"
---

<p>gd_fragment_index – retrieve the fragment containing a Dirfile field</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_fragment_index(const DIRFILE *dirfile, const char *entry_name);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_fragment_index</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and returns the index number of the fragment defining the field or alias named <i>entry_name</i>.</p>
<p>This is one of the few GetData functions which does not resolve aliases: supplying the name of an alias as <i>entry_name</i> will return the index of the fragment containing the alias itself and not that of its target.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_fragment_index</b>() returns the requested fragment index, which is never negative. On error, <b>gd_fragment_index</b>() returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The entry specified by <i>entry_name</i> was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_fragment_index</b>() function appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_fragment_index</b>().</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_open</b>(3), <b>gd_entry</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_fragmentname</b>(3), <b>gd_parent_fragment</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>
