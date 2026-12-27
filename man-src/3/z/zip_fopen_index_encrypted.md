---
title: "zip_fopen_index_encrypted(3)"
name: "zip_fopen_index_encrypted"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_fopen_index_encrypted/"
description: "zip_fopen_encrypted, zip_fopen_index_encrypted – open encrypted file in zip archive for reading"
---

<p><code>zip_fopen_encrypted</code>, <code>zip_fopen_index_encrypted</code> – open encrypted file in zip archive for reading</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_file_t *
zip_fopen_encrypted(zip_t *archive, const char *fname, zip_flags_t flags, const char *password);
zip_file_t *
zip_fopen_index_encrypted(zip_t *archive, zip_uint64_t index, zip_flags_t flags, const char *password);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_fopen_encrypted</code>() function opens the encrypted file name <var>fname</var> in <var>archive</var> using the password given in the <var>password</var> argument. If <var>password</var> is <code>NULL</code> or the empty string, the default password is used (see zip_set_default_password(3)). The <var>flags</var> argument are the same as for zip_fopen(3).</p>
<p>The <code>zip_fopen_index_encrypted</code>() function opens the file at position <var>index</var>, see zip_fopen_index(3). These functions are called automatically by zip_fopen(3); you only need to call them if you want to specify a non-default password (see zip_set_default_password(3)).</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, a <var>struct zip_file</var> pointer is returned. Otherwise, <code>NULL</code> is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt>[<code>ZIP_ER_NOPASSWD</code>]</dt> 
<dd>No password was provided.</dd>
</dl>
<p>The function <code>zip_fopen_encrypted</code>() may also fail and set <var>zip_err</var> for any of the errors specified for the routine zip_fopen(3).</p>
<p>The function <code>zip_fopen_index_encrypted</code>() may also fail and set <var>zip_err</var> for any of the errors specified for the routine zip_fopen_index(3).</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_fclose(3), zip_fopen(3), zip_fread(3), zip_get_num_entries(3), zip_name_locate(3)</p> <h2>HISTORY</h2>
<p><code>zip_fopen_encrypted</code>() and <code>zip_fopen_index_encrypted</code>() were added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p> <h2>CAVEATS</h2>
<p>The zip file format provides very limited possibility for password verification (a short hash of is compared against one byte in the zip archive). For this reason, reading a file while using an incorrect password may immediately fail with <code>ZIP_ER_WRONGPASSWD</code>, but if the mismatch is not detected, a zlib error may be returned later instead. Since zlib errors can also be caused by broken compressed data, there is no way to make sure if the password was incorrect or if it was correct, but the compressed data was invalid.</p>
