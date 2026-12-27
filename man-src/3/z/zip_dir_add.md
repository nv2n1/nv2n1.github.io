---
title: "zip_dir_add(3)"
name: "zip_dir_add"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_dir_add/"
description: "zip_dir_add – add directory to zip archive"
---

<p><code>zip_dir_add</code> – add directory to zip archive</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int64_t
zip_dir_add(zip_t *archive, const char *name, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_dir_add</code>() adds a directory to a zip archive. The argument <var>archive</var> specifies the zip archive to which the directory should be added. <var>name</var> is the directory's name in the zip archive.</p>
<p>This function adds an entry to the archive. It does not check whether a directory with that name exists in the file system, nor does it add its contents if it does. The <var>flags</var> argument can be any of:</p>
<dl> 
<dt><code>ZIP_FL_ENC_GUESS</code></dt> 
<dd>Guess encoding of <var>name</var> (default). (Only CP-437 and UTF-8 are recognized.)</dd> 
<dt><code>ZIP_FL_ENC_UTF_8</code></dt> 
<dd>Interpret <var>name</var> as UTF-8.</dd> 
<dt><code>ZIP_FL_ENC_CP437</code></dt> 
<dd>Interpret <var>name</var> as code page 437 (CP-437).</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the index of the new entry in the archive is returned. Otherwise, -1 is returned and the error code in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_dir_add</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_EXISTS</code>]</dt> 
<dd>There is already an entry called <var>name</var> in the archive.</dd> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>archive</var> or <var>name</var> are <code>NULL</code>, or invalid UTF-8 encoded file names.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_add(3)</p> <h2>HISTORY</h2>
<p><code>zip_dir_add</code>() was added in libzip 0.11.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
