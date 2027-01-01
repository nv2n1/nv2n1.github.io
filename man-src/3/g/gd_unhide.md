---
title: "gd_unhide(3)"
name: "gd_unhide"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_unhide/"
description: "gd_hide, gd_unhide – hide or unhide a Dirfile database entry"
---

<p>gd_hide, gd_unhide – hide or unhide a Dirfile database entry</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_hide(const DIRFILE *dirfile, const char *entry_name);
int gd_unhide(const DIRFILE *dirfile, const char *entry_name);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_hide</b>() function hides the field or alias called <i>entry_name</i> in the <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and indicates whether the field or alias called is hidden or not. Similarly, the <b>gd_unhide</b>() function unhides the specified entry. An entry can also be hidden or unhidden using <b>gd_alter_entry</b>(3).</p>
<p>By default, a hidden entry does not appear in the lists returned by the functions <b>gd_match_entries</b>(3), <b>gd_entry_list</b>(3) <b>gd_constants</b>(3), or <b>gd_strings</b>(3), including the special-case versions of <b>gd_entry_list</b>(3) such as <b>gd_field_list</b>(3). These omissions are also reflected in the counts returned by the corresponding field counting function <b>gd_nentries</b>(3) and it's special-case versions (<b>gd_nfields</b>(3), &amp;c.).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_hide</b>() and <b>gd_unhide</b>() return zero. On error, they return a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the affected format specification fragments was protected from change.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_hide</b>() and <b>gd_unhide</b>() functions appeared in GetData-0.8.0.</p>
<p>In GetData-0.10.0, the error return from these functions changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_alter_entry</b>(3), <b>gd_field_list</b>(3), <b>gd_hidden</b>(3), <b>gd_nfields</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>
