---
title: "zip_file_extra_field_get_by_id(3)"
name: "zip_file_extra_field_get_by_id"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_extra_field_get_by_id/"
description: "zip_file_extra_field_get, zip_file_extra_field_get_by_id – get extra field for file in zip"
---

<p><code>zip_file_extra_field_get</code>, <code>zip_file_extra_field_get_by_id</code> – get extra field for file in zip</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
const zip_uint8_t *
zip_file_extra_field_get(zip_t *archive, zip_uint64_t index, zip_uint16_t extra_field_index, zip_uint16_t *idp, zip_uint16_t *lenp, zip_flags_t flags);
const zip_uint8_t *
zip_file_extra_field_get_by_id(zip_t *archive, zip_uint64_t index, zip_uint16_t extra_field_id, zip_uint16_t extra_field_index, zip_uint16_t *lenp, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_file_extra_field_get</code>() function returns the extra field with index <var>extra_field_index</var> for the file at position <var>index</var> in the zip archive. This pointer should not be modified or <a href="/docs/linux/man/3-free/">free</a>(3)'d, and becomes invalid when <var>archive</var> is closed. If <var>idp</var> is not <code>NULL</code>, the integer to which it points will be set to the ID (two-byte signature) of the selected extra field. If <var>lenp</var> is not <code>NULL</code>, the integer to which it points will be set to the length of the extra field. Generally speaking, <var>lenp</var> and <var>idp</var> should be passed since only the extra field data is returned (i.e., neither the ID nor the length, if the <var>idp</var> and <var>lenp</var> arguments are not provided).</p>
<p>The following <var>flags</var> are supported:</p> <dl> 
<dt><code>ZIP_FL_CENTRAL</code></dt> 
<dd>Return extra fields from the archive's central directory.</dd> 
<dt><code>ZIP_FL_LOCAL</code></dt> 
<dd>Return extra fields from the local file headers.</dd> 
<dt><code>ZIP_FL_UNCHANGED</code></dt> 
<dd>Return the original unchanged extra fields, ignoring any changes made.</dd>
</dl> <p>The <code>zip_file_extra_field_get_by_id</code>() function returns the extra field with ID (two-byte signature) <var>extra_field_id</var> and index <var>extra_field_index</var> (in other words, the <var>extra_field_index</var>'th extra field with ID <var>extra_field_id</var>) The other arguments are the same as for <code>zip_file_extra_field_get</code>().</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, a pointer to an extra field is returned, or <code>NULL</code> if there is no extra field with that <var>extra_field_index</var> for the file with index <var>index</var>. In case of an error, <code>NULL</code> is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_file_extra_field_get</code>() and <code>zip_file_extra_field_get_by_id</code>() fail if:</p>
<dl> 
<dt>[<code>ZIP_ER_NOENT</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>, or <var>extra_field_index</var> is not a valid extra file index (for ID <var>extra_field_id</var>).</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_extra_field_delete(3), zip_file_extra_field_set(3), zip_file_extra_fields_count(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_extra_field_get</code>() and <code>zip_file_extra_field_get_by_id</code>() were added in libzip 0.11.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p> <h2>CAVEATS</h2>
<p>Please note that the extra field IDs 0x0001 (ZIP64 extension), 0x6375 (Infozip UTF-8 comment), and 0x7075 (Infozip UTF-8 file name) can not be read using <code>zip_file_extra_field_get</code>() since they are used by libzip(3) internally.</p>
