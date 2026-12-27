---
title: "zip_file_set_comment(3)"
name: "zip_file_set_comment"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_set_comment/"
description: "zip_file_set_comment – set comment for file in zip"
---

<p><code>zip_file_set_comment</code> – set comment for file in zip</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_file_set_comment(zip_t *archive, zip_uint64_t index, const char *comment, zip_uint16_t len, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_file_set_comment</code>() function sets the comment for the file at position <var>index</var> in the zip archive to <var>comment</var> of length <var>len</var>. If <var>comment</var> is <code>NULL</code> and <var>len</var> is 0, the file comment will be removed. The <var>flags</var> argument can be any of:</p>
<dl> 
<dt><code>ZIP_FL_ENC_GUESS</code></dt> 
<dd>Guess encoding of <var>comment</var> (default). (Only CP-437 and UTF-8 are recognized.)</dd> 
<dt><code>ZIP_FL_ENC_UTF_8</code></dt> 
<dd>Interpret <var>comment</var> as UTF-8.</dd> 
<dt><code>ZIP_FL_ENC_CP437</code></dt> 
<dd>Interpret <var>comment</var> as code page 437 (CP-437).</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error information in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_file_set_comment</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>, or <var>len</var> is less than 0 or longer than the maximum comment length in a zip file (65535), or <var>comment</var> is not a valid UTF-8 encoded string.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd> 
<dt>[<code>ZIP_ER_RDONLY</code>]</dt> 
<dd>The <var>archive</var> was opened in read-only mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_get_comment(3), zip_get_archive_comment(3), zip_set_archive_comment(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_set_comment</code>() was added in libzip 0.11.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
