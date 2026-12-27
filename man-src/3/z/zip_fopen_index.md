---
title: "zip_fopen_index(3)"
name: "zip_fopen_index"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_fopen_index/"
description: "zip_fopen, zip_fopen_index – open file in zip archive for reading"
---

<p><code>zip_fopen</code>, <code>zip_fopen_index</code> – open file in zip archive for reading</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_file_t *
zip_fopen(zip_t *archive, const char *fname, zip_flags_t flags);
zip_file_t *
zip_fopen_index(zip_t *archive, zip_uint64_t index, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_fopen</code>() function opens the file name <var>fname</var> in <var>archive</var>. The <var>flags</var> argument specifies how the name lookup should be done, according to the values are described in zip_name_locate(3). Also, the following values may be <i>or</i>'ed to it.</p> <dl> 
<dt><code>ZIP_FL_COMPRESSED</code></dt> 
<dd>Read the compressed data. Otherwise the data is uncompressed by <code>zip_fread</code>().</dd> 
<dt><code>ZIP_FL_UNCHANGED</code></dt> 
<dd>Read the original data from the zip archive, ignoring any changes made to the file; this is not supported by all data sources.</dd>
</dl> <p>The <code>zip_fopen_index</code>() function opens the file at position <var>index</var>.</p>
<p>If encrypted data is encountered, the functions call zip_fopen_encrypted(3) or zip_fopen_index_encrypted(3) respectively, using the default password set with zip_set_default_password(3).</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, a <var>struct zip_file</var> pointer is returned. Otherwise, <code>NULL</code> is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt>[<code>ZIP_ER_CHANGED</code>]</dt> 
<dd>The file data has been changed and the data source does not support rereading data.</dd> 
<dt>[<code>ZIP_ER_COMPNOTSUPP</code>]</dt> 
<dd>The compression method used is not supported.</dd> 
<dt>[<code>ZIP_ER_ENCRNOTSUPP</code>]</dt> 
<dd>The encryption method used is not supported.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd> 
<dt>[<code>ZIP_ER_NOPASSWD</code>]</dt> 
<dd>The file is encrypted, but no password has been provided.</dd> 
<dt>[<code>ZIP_ER_READ</code>]</dt> 
<dd>A file read error occurred.</dd> 
<dt>[<code>ZIP_ER_SEEK</code>]</dt> 
<dd>A file seek error occurred.</dd> 
<dt>[<code>ZIP_ER_WRONGPASSWD</code>]</dt> 
<dd>The provided password does not match the password used for encryption. Note that some incorrect passwords are not detected by the check done by <code>zip_fopen</code>().</dd> 
<dt>[<code>ZIP_ER_ZLIB</code>]</dt> 
<dd>Initializing the zlib stream failed.</dd>
</dl>
<p>The function <code>zip_fopen</code>() may also fail and set <var>zip_err</var> for any of the errors specified for the routine zip_name_locate(3).</p>
<p>The function <code>zip_fopen_index</code>() may also fail with <code>ZIP_ER_INVAL</code> if <var>index</var> is invalid.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_fclose(3), zip_fread(3), zip_fseek(3), zip_get_num_entries(3), zip_name_locate(3), zip_set_default_password(3)</p> <h2>HISTORY</h2>
<p><code>zip_fopen</code>() and <code>zip_fopen_index</code>() were added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
