---
title: "gd_alias_target(3)"
name: "gd_alias_target"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_alias_target/"
description: "gd_alias_target – determine the target of an alias defined in a Dirfile database"
---

<p>gd_alias_target – determine the target of an alias defined in a Dirfile database</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
const char *gd_alias_target(DIRFILE *dirfile, const char *alias_name);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_alias_target</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and determines the target field code of the alias specified by <i>alias_name</i>.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
<p>Note: the target may itself be the an alias, which will have its own target. To obtain the canonical name of the field ultimately referenced by <i>alias_name</i>, pass it to <b>gd_entry</b>(3) and inspect the <i>field</i> member of the gd_entry_t structure returned.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_alias_target</b>() returns a pointer to a read-only character string containing the name of the target of the specified alias. On error, <b>gd_alias_target</b>() returns NULL and sets the dirfile error a non-zero error value. Possible error values are:</p>
<dl> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The name <i>alias_name</i> was not found in the dirfile. <b>GD_E_BAD_DIRFILE</b> The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The entry specified by <i>alias_name</i> was not an alias.</dd>
</dl>
<p>The dirfile error may be retrieved by calling <b>gd_error</b>(3). A descriptive error string for the last error encountered can be obtained from a call to <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The function <b>gd_alias_target</b>() appeared in GetData-0.8.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_aliases</b>(3), <b>gd_entry</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>
