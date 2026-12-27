---
title: "zip_file_get_comment(3)"
name: "zip_file_get_comment"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_get_comment/"
description: "zip_file_get_comment – get comment for file in zip"
---

<p><code>zip_file_get_comment</code> – get comment for file in zip</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
const char *
zip_file_get_comment(zip_t *archive, zip_uint64_t index, zip_uint32_t *lenp, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_file_get_comment</code>() function returns the comment for the file at position <var>index</var> in the zip archive. The name is in UTF-8 encoding unless <code>ZIP_FL_ENC_RAW</code> was specified (see below). This pointer should not be modified or <a href="/docs/linux/man/3-free/">free</a>(3)'d, and becomes invalid when <var>archive</var> is closed. If <var>lenp</var> is not <code>NULL</code>, the integer to which it points will be set to the length of the comment. If <var>flags</var> is set to <code>ZIP_FL_UNCHANGED</code>, the original unchanged comment is returned.</p>
<p>Additionally, the following <var>flags</var> are supported:</p> <dl> 
<dt><code>ZIP_FL_ENC_RAW</code></dt> 
<dd>Return the unmodified comment as it is in the ZIP archive.</dd> 
<dt><code>ZIP_FL_ENC_GUESS</code></dt> 
<dd>(Default.) Guess the encoding of the comment in the ZIP archive and convert it to UTF-8, if necessary. (Only CP-437 and UTF-8 are recognized.)</dd> 
<dt><code>ZIP_FL_ENC_STRICT</code></dt> 
<dd>Follow the ZIP specification for file names and extend it to file comments, expecting them to be encoded in CP-437 in the ZIP archive (except if it is a UTF-8 comment from the special extra field). Convert it to UTF-8.</dd>
</dl><p><i>Note</i>: ASCII is a subset of both CP-437 and UTF-8.</p><h2>RETURN VALUES</h2>
<p>Upon successful completion, a pointer to the comment is returned, or <code>NULL</code> if there is no comment. In case of an error, <code>NULL</code> is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_file_get_comment</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_set_comment(3), zip_get_archive_comment(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_get_comment</code>() was added in libzip 0.11.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
