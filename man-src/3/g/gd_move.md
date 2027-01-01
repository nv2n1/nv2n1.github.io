---
title: "gd_move(3)"
name: "gd_move"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_move/"
description: "gd_move – move a Dirfile entry between format specification fragments"
---

<p>gd_move – move a Dirfile entry between format specification fragments</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_move(DIRFILE *dirfile, const char *field_code, int new_fragment, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_move</b>() function transfers the field or alias specified by <i>field_code</i>, which should not have a representation suffix, defined in the dirfile specified by <i>dirfile</i> from it's current format specification fragment to the fragment indexed by <i>new_fragment</i>. If the field is already defined in the fragment index by <i>new_fragment</i>, this function does nothing and returns no error.</p>
<p>If the new fragment has different affixes, the field will be renamed as part of the move. See <b>gd_rename</b>(3) for details on field renaming. The field is closed before moving, resulting in it's I/O pointer being reset to the beginning-of-field.</p>
<p>The <i>flags</i> parameter should be zero or more of the following flags, bitwise or'd together:</p>
<dl> 
<dt><b>GD_REN_DANGLE</b></dt> 
<dd>By default, if the move results in a change of name for the field due to differing fragment affixes, <b>ALIAS</b> entries pointing to this field will be updated with the field's new name. Specifying this flag prohibits this behaviour, turning these aliases into dangling aliases. If moving the field doesn't rename it, this flag is ignored.</dd> 
<dt><b>GD_REN_DATA</b></dt> 
<dd>If <i>field_code</i> specifies a <b>RAW</b> field, the binary file associated with the field will be translated to account for the possibly different encoding, endianness, and frame offset of the new format specification fragment. It will also be moved to a new directory, if necessary. <p>If this flag is not specified, no changes will be made to the binary file. If <i>field_code</i> specifies a field of type other than <b>RAW</b>, this flag is ignored.</p> <p>If the binary file is translated, and the frame offset of the destination fragment is larger than that of the source fragment, this will result in permanent deletion of data from the database. If the new frame offset is smaller than the old frame offset, the binary file will be padded at the front with zeroes.</p> </dd> 
<dt><b>GD_REN_FORCE</b></dt> 
<dd>Skip updating entries which would be invalid (see <b>gd_rename</b>(3) for details). By default, an invalid field causes the move to fail. If moving the field doesn't rename it, this flag is ignored.</dd> 
<dt><b>GD_REN_UPDB</b></dt> 
<dd>If moving the field renames it, update entries which use this field as an input to account for the new name (see <b>gd_rename</b>(3)). If moving the field doesn't rename it, this flag is ignored.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>gd_move</b>() returns zero. On error, a negative-valued error code is returned. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found, or else the move resulted in the field being renamed and the resultant metadata update tried to change a field code into something prohibited by a fragment's affixes.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>An attempt was made to move the immutable <i>INDEX</i> field.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The <i>new_fragment</i> argument did not index a valid format specification fragment.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while attempting to translate a binary file.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the source or destination format specification fragments was protected from change, or the binary data of the source or destination fragments was protected from change and binary file translation was requested.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The encoding scheme of the source or destination fragment is unknown.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>The encoding scheme of the source or destination fragment does not support binary file translation.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>NOTES</h2>
<p>A binary file translation occurs out-of-place. As a result, sufficient space must be present on the filesystem for both the binary file before translation and the binary file after translation.</p>
 <h2>HISTORY</h2>
<p>The <b>dirfile_move</b>() function appeared in GetData-0.5.0. It had no <i>flags</i> parameter. In place of <i>flags</i> was <b>int</b> <i>move_data</i>. Passing a non-zero value for this parameter had the same effect as the <b>GD_REN_DATA</b> flag does now.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_move</b>().</p>
<p>In all GetData-0.8.x releases, passing an alias name to this function would move the target of the alias. To move an alias itself, a separate function, <b>gd_move_alias</b>() was available.</p>
<p>In GetData-0.9.0, <b>gd_move_alias</b>() was removed. Also in this release, the <i>move_data</i> parameter was repaced with the <i>flags</i> parameter.</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_metaflush</b>(3), <b>gd_open</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
