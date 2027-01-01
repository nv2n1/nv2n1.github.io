---
title: "gd_madd_alias(3)"
name: "gd_madd_alias"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_madd_alias/"
description: "gd_add_alias, gd_madd_alias – add a field to a Dirfile"
---

<p>gd_add_alias, gd_madd_alias – add a field to a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_add_alias(DIRFILE *dirfile, const char *alias_name, const char *target_code, int fragment_index);
int gd_madd_alias(DIRFILE *dirfile, const char *parent, const char *alias_name, const char *target_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_add_alias</b>() function adds the alias named <i>alias_name</i> pointing to <i>target_code</i> to the fragment indexed by <i>fragment_index</i> in the dirfile specified by <i>dirfile</i>. The <b>gd_madd_alias</b>() function behaves similarly, but adds the field as a meta-entry under the field indicated by the field code <i>parent</i>.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_add_alias</b>() and <b>gd_madd_alias</b>() return zero. On error, a negative-valued error code is returned. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>Either the <i>alias_name</i> was invalid: containing an invalid character or lacking the containing fragment's namespace or affixes, or else the <i>parent</i> field code was not found, or was already a metafield.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The <i>fragment_index</i> specified was out of range.</dd> 
<dt><b>GD_E_DUPLICATE</b></dt> 
<dd>The <i>alias_name</i> parameter duplicated that of an already existing entry.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the fragment was protected from change. Or, the creation of a <b>RAW</b> field was attempted and the data of the fragment was protected.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The functions <b>gd_add_alias</b>() and <b>gd_madd_alias</b>() appeared in GetData-0.8.0.</p>
<p>In GetData-0.10.0, the error return from these functions changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_add</b>(3), <b>gd_alias_target</b>(3), <b>gd_entry</b>(3), <b>gd_madd</b>(3), <b>gd_metaflush</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
