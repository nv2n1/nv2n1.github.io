---
title: "zip_name_locate(3)"
name: "zip_name_locate"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_name_locate/"
description: "zip_name_locate – get index of file by name"
---

<p><code>zip_name_locate</code> – get index of file by name</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int64_t
zip_name_locate(zip_t *archive, const char *fname, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_name_locate</code>() function returns the index of the file named <var>fname</var> in <var>archive</var>. If <var>archive</var> does not contain a file with that name, -1 is returned.</p>
<p>If neither <code>ZIP_FL_ENC_RAW</code> nor <code>ZIP_FL_ENC_STRICT</code> are specified, guess the encoding of the name in the ZIP archive and convert it to UTF-8, if necessary, before comparing.</p>
<p>If neither <code>ZIP_FL_ENC_CP437</code> nor <code>ZIP_FL_ENC_UTF_8</code> are specified, guess the encoding of <var>fname</var>.</p>
<p>Only CP-437 and UTF-8 are recognized.</p>
<p>The <var>flags</var> are specified by <i>or</i>'ing the following values, or 0 for none of them.</p> <dl> 
<dt><code>ZIP_FL_NOCASE</code></dt> 
<dd>Ignore case distinctions. (Will only work well if the file names are ASCII.) With this flag, <code>zip_name_locate</code>() will be slow for archives with many files.</dd> 
<dt><code>ZIP_FL_NODIR</code></dt> 
<dd>Ignore directory part of file name in archive. With this flag, <code>zip_name_locate</code>() will be slow for archives with many files.</dd> 
<dt><code>ZIP_FL_ENC_GUESS</code></dt> 
<dd>This flag has no effect (its value is 0); it can be used to explicitly denote the absence of encoding flags.</dd> 
<dt><code>ZIP_FL_ENC_RAW</code></dt> 
<dd>Compare <var>fname</var> against the unmodified names as they are in the ZIP archive, without converting them to UTF-8.</dd> 
<dt><code>ZIP_FL_ENC_STRICT</code></dt> 
<dd>Follow the ZIP specification and expect CP-437 encoded names in the ZIP archive (except if they are explicitly marked as UTF-8). Convert them to UTF-8 before comparing.</dd> 
<dt><code>ZIP_FL_ENC_CP437</code></dt> 
<dd><var>fname</var> is encoded as CP-437.</dd> 
<dt><code>ZIP_FL_ENC_UTF_8</code></dt> 
<dd><var>fname</var> is encoded as UTF-8.</dd>
</dl> <p><i>Note</i>: ASCII is a subset of both CP-437 and UTF-8.</p> <h2>RETURN VALUES</h2>
<p><code>zip_name_locate</code>() returns the index of the file named <var>fname</var> or -1, if <var>archive</var> does not contain an entry of that name.</p> <h2>ERRORS</h2>
<p><code>zip_name_locate</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd>One of the arguments is invalid.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd> 
<dt>[<code>ZIP_ER_NOENT</code>]</dt> 
<dd>No entry of the name <var>fname</var> is found in the archive.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_get_name(3)</p> <h2>HISTORY</h2>
<p><code>zip_name_locate</code>() was added in libzip 0.6. In libzip 0.11 the return type was changed from <var>int</var> to <var>zip_int64_t</var>. In libzip 0.11 the type of <var>flags</var> was changed from <var>int</var> to <var>zip_flags_t</var>.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
