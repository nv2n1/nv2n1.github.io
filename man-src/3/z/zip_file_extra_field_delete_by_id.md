---
title: "zip_file_extra_field_delete_by_id(3)"
name: "zip_file_extra_field_delete_by_id"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_extra_field_delete_by_id/"
description: "zip_file_extra_field_delete, zip_file_extra_field_delete_by_id – delete extra field for file in zip"
---

<p><code>zip_file_extra_field_delete</code>, <code>zip_file_extra_field_delete_by_id</code> – delete extra field for file in zip</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_file_extra_field_delete(zip_t *archive, zip_uint64_t index, zip_uint16_t extra_field_index, zip_flags_t flags);
int
zip_file_extra_field_delete_by_id(zip_t *archive, zip_uint64_t index, zip_uint16_t extra_field_id, zip_uint16_t extra_field_index, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_file_extra_field_delete</code>() function deletes the extra field with index <var>extra_field_index</var> for the file at position <var>index</var> in the zip archive.</p>
<p>If <var>extra_field_index</var> is <code>ZIP_EXTRA_FIELD_ALL</code>, then all extra fields will be deleted.</p>
<p>The following <var>flags</var> are supported:</p> <dl> 
<dt><code>ZIP_FL_CENTRAL</code></dt> 
<dd>Delete extra fields from the archive's central directory.</dd> 
<dt><code>ZIP_FL_LOCAL</code></dt> 
<dd>Delete extra fields from the local file headers.</dd>
</dl> <p>The <code>zip_file_extra_field_delete_by_id</code>() function deletes the extra field with ID (two-byte signature) <var>extra_field_id</var> and index <var>extra_field_index</var> (in other words, the <var>extra_field_index</var>'th extra field with ID <var>extra_field_id</var>) The other arguments are the same as for <code>zip_file_extra_field_delete</code>() (<code>ZIP_EXTRA_FIELD_ALL</code> will delete all extra fields of the specified ID).</p>
<p>Please note that due to the library design, the index of an extra field may be different between central directory and local file headers. For this reason, it is not allowed to specify both <code>ZIP_FL_CENTRAL</code> and <code>ZIP_FL_LOCAL</code> in <var>flags</var>, except when deleting all extra fields (i.e., <var>extra_field_index</var> being <code>ZIP_EXTRA_FIELD_ALL</code>).</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_file_extra_field_delete</code>() and <code>zip_file_extra_field_delete_by_id</code>() fail if:</p>
<dl> 
<dt>[<code>ZIP_ER_NOENT</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_extra_field_get(3), zip_file_extra_field_set(3), zip_file_extra_fields_count(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_extra_field_delete</code>() and <code>zip_file_extra_field_delete_by_id</code>() were added in libzip 0.11.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
