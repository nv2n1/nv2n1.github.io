---
title: "gd_alter_affixes(3)"
name: "gd_alter_affixes"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_alter_affixes/"
description: "gd_alter_affixes – modify the field affixes of a fragments in a Dirfile"
---

<p>gd_alter_affixes – modify the field affixes of a fragments in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_alter_affixes(DIRFILE *dirfile, int fragment_index, const char *prefix, const char *suffix);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_alter_affixes</b>() function sets the root namespace, field prefix and suffix of fields defined in the format specification fragment given by <i>fragment_index</i> to <i>prefix</i> and <i>suffix</i> in the <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i>.</p>
<p>The <i>prefix</i> may contain a root namespace for the fragment, separated from the prefix by a dot (<b>.</b>). If it does not contain a namespace, the fragment's root namespace is not changed. To remove a root namespace, explicitly specify the null namespace via a leading dot in <i>prefix</i>.</p>
<p>The field prefix and suffix are affixed to all field codes found in the specified fragment. If the parent fragment to the modified fragment contains field affixes themselves, they should be included in the affixes passed to <b>gd_alter_affixes</b>(). If <i>prefix</i> or <i>suffix</i> is NULL, the corresponding affix will be unchanged. To remove an affix, set it to the parent fragment's corresponding affix, which may be the empty string (&quot;&quot;).</p>
<p>It is not possible to set affixes on the root format file (i.e. <i>fragment_index</i> may not be zero).</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_alter_affixes</b>() returns zero. On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The supplied <i>prefix</i> or <i>suffix</i> contained invalid characters.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied index was out of range.</dd> 
<dt><b>GD_E_DUPLICATE</b></dt> 
<dd>The supplied affixes would result in one or more field codes duplicating an existing field code.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the given fragment's parent fragment was protected from change.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>NOTES</h2>
<p>The function <b>gd_fragment_namespace</b>(3) can also be used to modify the root namespace.</p>
 <h2>HISTORY</h2>
<p>The function <b>gd_alter_affixes</b>() appeared in GetData-0.8.0.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_fragment_affixes</b>(3), <b>gd_include_affix</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
