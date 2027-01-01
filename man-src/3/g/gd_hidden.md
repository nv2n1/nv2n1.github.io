---
title: "gd_hidden(3)"
name: "gd_hidden"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_hidden/"
description: "gd_hidden – check whether a Dirfile entry is hidden or not"
---

<p>gd_hidden – check whether a Dirfile entry is hidden or not</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_hidden(const DIRFILE *dirfile, const char *entry_name);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_hidden</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> to determine whether the field or alias called <i>entry_name</i> is hidden or not. This information is also available in the entry object proved by <b>gd_entry</b>(3).</p>
<p>By default, a hidden entry does not appear in the lists returned by the functions <b>gd_match_entries</b>(3), <b>gd_entry_list</b>(3) <b>gd_constants</b>(3), or <b>gd_strings</b>(3), including the special-case versions of <b>gd_entry_list</b>(3) such as <b>gd_field_list</b>(3). These omissions are also reflected in the counts returned by the corresponding field counting function <b>gd_nentries</b>(3) and it's special-case versions (<b>gd_nfields</b>(3), &amp;c.).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_hidden</b>() returns one if the field or alias is hidden, or zero if the entry is not hidden.</p>
<p>On error, it returns a negative-valued error code. (As a result, the caller checking simply whether the return value of this function is non-zero is usually an error.) Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_hidden</b>() function appeared in GetData-0.8.0.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_entry</b>(3), <b>gd_field_list</b>(3), <b>gd_hide</b>(3), <b>gd_nfields</b>(3), <b>gd_open</b>(3), <b>gd_unhide</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>
