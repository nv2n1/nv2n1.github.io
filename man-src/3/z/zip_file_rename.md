---
title: "zip_file_rename(3)"
name: "zip_file_rename"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_rename/"
description: "zip_file_rename – rename file in zip archive"
---

<p><code>zip_file_rename</code> – rename file in zip archive</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_file_rename(zip_t *archive, zip_uint64_t index, const char *name, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The file at position <var>index</var> in the zip archive <var>archive</var> is renamed to <var>name</var>. The <var>flags</var> argument can be any of:</p>
<dl> 
<dt><code>ZIP_FL_ENC_GUESS</code></dt> 
<dd>Guess encoding of <var>name</var> (default). (Only CP-437 and UTF-8 are recognized.)</dd> 
<dt><code>ZIP_FL_ENC_UTF_8</code></dt> 
<dd>Interpret <var>name</var> as UTF-8.</dd> 
<dt><code>ZIP_FL_ENC_CP437</code></dt> 
<dd>Interpret <var>name</var> as code page 437 (CP-437).</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_file_rename</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_DELETED</code>]</dt> 
<dd>The file to be renamed has been deleted from the archive.</dd> 
<dt>[<code>ZIP_ER_EXISTS</code>]</dt> 
<dd>There is already a file called <var>name</var> in the archive.</dd> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>, <var>name is</var> <code>NULL</code>, the empty string, or not a valid UTF-8 encoded string. Also a file cannot be renamed to a directory or vice versa. Directories are denoted by a trailing slash.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_unchange(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_rename</code>() was added in libzip 0.11.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
