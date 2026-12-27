---
title: "zip_file_extra_fields_count_by_id(3)"
name: "zip_file_extra_fields_count_by_id"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_extra_fields_count_by_id/"
description: "zip_file_extra_fields_count, zip_file_extra_fields_count_by_id – count extra fields for file in zip"
---

<p><code>zip_file_extra_fields_count</code>, <code>zip_file_extra_fields_count_by_id</code> – count extra fields for file in zip</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int16_t
zip_file_extra_fields_count(zip_t *archive, zip_uint64_t index, zip_flags_t flags);
zip_int16_t
zip_file_extra_fields_count_by_id(zip_t *archive, zip_uint64_t index, zip_uint16_t extra_field_id, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_file_extra_fields_count</code>() function counts the extra fields for the file at position <var>index</var> in the zip archive.</p>
<p>The following <var>flags</var> are supported:</p> <dl> 
<dt><code>ZIP_FL_CENTRAL</code></dt> 
<dd>Count extra fields from the archive's central directory.</dd> 
<dt><code>ZIP_FL_LOCAL</code></dt> 
<dd>Count extra fields from the local file headers.</dd> 
<dt><code>ZIP_FL_UNCHANGED</code></dt> 
<dd>Count the original unchanged extra fields, ignoring any changes made.</dd>
</dl> <p>The <code>zip_file_extra_fields_count_by_id</code>() function counts the extra fields with ID (two-byte signature) <var>extra_field_id</var>. The other arguments are the same as for <code>zip_file_extra_fields_count</code>().</p>
<p>Extra fields that are the same in the central directory and the local file header are merged into one. Therefore, the counts with <code>ZIP_FL_CENTRAL</code> and <code>ZIP_FL_LOCAL</code> do not need to add up to the same value as when given <code>ZIP_FL_CENTRAL|ZIP_FL_LOCAL</code> at the same time.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the requested number of extra fields is returned. Otherwise, -1 is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_file_extra_fields_count</code>() and <code>zip_file_extra_fields_count_by_id</code>() fail if:</p>
<dl> 
<dt>[<code>ZIP_ER_NOENT</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_extra_field_delete(3), zip_file_extra_field_get(3), zip_file_extra_field_set(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_extra_fields_count</code>() and <code>zip_file_extra_fields_count_by_id</code>() were added in libzip 0.11.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
