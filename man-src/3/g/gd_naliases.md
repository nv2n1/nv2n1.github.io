---
title: "gd_naliases(3)"
name: "gd_naliases"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_naliases/"
description: "gd_naliases – report the number of aliases of a field in a Dirfile"
---

<p>gd_naliases – report the number of aliases of a field in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
unsigned int gd_naliases(DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_naliases</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and counts the number of aliases of the entry (including the entry's name) specified by <i>field_code</i>.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_naliases</b>() returns an unsigned integer indicating the number of aliases of the specified field code in the dirfile. If successful, this count will be at least one.</p>
<p>On error, this function returns zero and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The supplied field code was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_naliases</b>() function appeared in GetData-0.8.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_aliases</b>(3), <b>gd_alias_target</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>
