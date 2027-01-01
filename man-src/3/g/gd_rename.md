---
title: "gd_rename(3)"
name: "gd_rename"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_rename/"
description: "gd_rename – change the name of a Dirfile field or alias"
---

<p>gd_rename – change the name of a Dirfile field or alias</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_rename(DIRFILE *dirfile, const char *old_code, const char *new_name, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_rename</b>() function changes the name of the field or alias specified by <i>old_code</i>, which should not contain a representation suffix, defined in the dirfile specified by <i>dirfile</i> to <i>new_name</i>. If the new name is the same as the old name, this function does nothing and returns no error.</p>
<p>When renaming a metafield, the metafield should be specified in <i>old_code</i> by its full (slashed) field code, while <i>new_name</i> should only contain the new name (without slash).</p>
<p>If <i>old_code</i> specifies a top-level field with meta subfields, the subfields will be renamed, too. By default, this function also updates <b>ALIAS</b> entries whose target contains <i>old_code</i> to point to the new field. Similarly, specifying the <b>GD_REN_UPDB</b> flag will cause this function to modify any field entry containing <i>old_code</i>. As a result, this function may cause more than one metadata fragment to be modified.</p>
<p>The <i>flags</i> parameter should be zero or more of the following flags, bitwise or'd together:</p>
<dl> 
<dt><b>GD_REN_DANGLE</b></dt> 
<dd>Don't update <b>ALIAS</b> entries, instead turning them into dangling aliases.</dd> 
<dt><b>GD_REN_DATA</b></dt> 
<dd>if <i>old_code</i> specifies a <b>RAW</b> field, the binary file associated with the field will be renamed as well. Without this flag, no changes are made to the binary file. In this case, the field's I/O pointer will be reset to the beginning-of-frame. If <i>field_code</i> specifies a field of type other than <b>RAW</b>, this flag is ignored.</dd> 
<dt><b>GD_REN_FORCE</b></dt> 
<dd>When updating field metadata (either the target of an alias, or else when specified along with <b>GD_REN_UPDB</b>), skip updating field codes which would be invalid (due to <b>/INCLUDE</b> affixes). Without this flag, such invalid field codes causes this function to fail with the error <b>GD_E_BAD_CODE</b>.</dd> 
<dt><b>GD_REN_UPDB</b></dt> 
<dd>Rename the field in any other field specifications which use this field as an input (either as a vector input field to a derived field, or else as a scalar field parameter). Without this flag, fields which depend on the old name of this field are left unmodified.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>gd_rename</b>() returns zero. On error, a negative-valued error code is returned. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>old_code</i> was not found. Or else the resultant metadata update tried to change a field code into something prohibited by a fragment's affixes.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>An attempt was made to rename the immutable <i>INDEX</i> field.</dd> 
<dt><b>GD_E_DUPLICATE</b></dt> 
<dd>The new name specified is already in use by another entry.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while attempting to rename the binary file.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the format specification fragment containing the renamed entry, or another entry affected by this change, was protected from change, or the binary data of the fragment was protected from change and a binary file move was requested.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The encoding scheme of the specified field could not be determined or was not understood by GetData.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>The encoding scheme of the field does not support binary file renaming.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>dirfile_rename</b>() function appeared in GetData-0.5.0. It had no <i>flags</i> argument. In its place was <b>int</b> <i>move_data</i>. Passing a non-zero value for this parameter has the same effect as the <b>GD_REN_DATA</b> flag does now.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_rename</b>().</p>
<p>In GetData-0.8.0, the <i>move_data</i> parameter was replaced with the <i>flags</i> parameter. The only flags available were <b>GD_REN_DATA</b> and <b>GD_REN_UBDB</b>.</p>
<p>The flags <b>GD_REN_DANGLE</b> and <b>GD_REN_FORCE</b> flags appeared in GetData-0.9.0.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_metaflush</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
