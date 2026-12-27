---
title: "zip_file_extra_field_set(3)"
name: "zip_file_extra_field_set"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_extra_field_set/"
description: "zip_file_extra_field_set – set extra field for file in zip"
---

<p><code>zip_file_extra_field_set</code> – set extra field for file in zip</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_file_extra_field_set(zip_t *archive, zip_uint64_t index, zip_uint16_t extra_field_id, zip_uint16_t extra_field_index, const zip_uint8_t *extra_field_data, zip_uint16_t len, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_file_extra_field_set</code>() function sets the extra field with ID (two-byte signature) <var>extra_field_id</var> and index <var>extra_field_index</var> for the file at position <var>index</var> in the zip archive. The extra field's data will be set to <var>extra_field_data</var> and length <var>len</var>. If a new entry shall be appended, set <var>extra_field_index</var> to <code>ZIP_EXTRA_FIELD_NEW</code>.</p>
<p>At least one of the following <var>flags</var> must be set:</p> <dl> 
<dt><code>ZIP_FL_CENTRAL</code></dt> 
<dd>Set extra field in the archive's central directory.</dd> 
<dt><code>ZIP_FL_LOCAL</code></dt> 
<dd>Set extra field in the local file headers.</dd>
</dl> <p>Please note that the extra field IDs 0x0001 (ZIP64 extension), 0x6375 (Infozip UTF-8 comment), and 0x7075 (Infozip UTF-8 file name) can not be set using <code>zip_file_extra_field_set</code>() since they are set by libzip(3) automatically when needed.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_file_extra_field_set</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd>The extra field size is too large (ID and length need 4 bytes; the maximum length of all extra fields for one file combined is 65536 bytes). This error also occurs if <var>extra_field_index</var> is too large.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd> 
<dt>[<code>ZIP_ER_NOENT</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_extra_field_delete(3), zip_file_extra_field_get(3), zip_file_extra_fields_count(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_extra_field_set</code>() was added in libzip 0.11.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
