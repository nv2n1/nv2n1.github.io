---
title: "zip_get_name(3)"
name: "zip_get_name"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_get_name/"
description: "zip_get_name – get name of file by index"
---

<p><code>zip_get_name</code> – get name of file by index</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
const char *
zip_get_name(zip_t *archive, zip_uint64_t index, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_get_name</code>() function returns the name of the file at position <var>index</var> in <var>archive</var>. The name is in UTF-8 encoding unless <code>ZIP_FL_ENC_RAW</code> was specified (see below).</p>
<p>If <var>flags</var> is set to <code>ZIP_FL_UNCHANGED</code>, the original unchanged filename is returned. The returned string must not be modified or freed, and becomes invalid when <var>archive</var> is closed.</p>
<p>Additionally, the following <var>flags</var> are supported:</p> <dl> 
<dt><code>ZIP_FL_ENC_RAW</code></dt> 
<dd>Return the unmodified names as it is in the ZIP archive.</dd> 
<dt><code>ZIP_FL_ENC_GUESS</code></dt> 
<dd>(Default.) Guess the encoding of the name in the ZIP archive and convert it to UTF-8, if necessary. (Only CP-437 and UTF-8 are recognized.)</dd> 
<dt><code>ZIP_FL_ENC_STRICT</code></dt> 
<dd>Follow the ZIP specification and expect CP-437 encoded names in the ZIP archive (except if they are explicitly marked as UTF-8). Convert it to UTF-8.</dd>
</dl><p><i>Note</i>: ASCII is a subset of both CP-437 and UTF-8.</p><h2>RETURN VALUES</h2>
<p>Upon successful completion, a pointer to the name is returned. Otherwise, <code>NULL</code> and the error code in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_get_name</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_DELETED</code>]</dt> 
<dd><var>index</var> refers to a file that has been deleted (see zip_delete(3)).</dd> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>, or <var>index</var> points to an added file and <code>ZIP_FL_UNCHANGED</code> is set.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_name_locate(3)</p> <h2>HISTORY</h2>
<p><code>zip_get_name</code>() was added in libzip 0.6. In libzip 0.10 the type of <var>index</var> was changed from <var>int</var> to <var>zip_uint64_t</var>. In libzip 0.11 the type of <var>flags</var> was changed from <var>int</var> to <var>zip_flags_t</var>.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
