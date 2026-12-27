---
title: "zip_get_archive_flag(3)"
name: "zip_get_archive_flag"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_get_archive_flag/"
description: "zip_get_archive_flag – get status flags for zip"
---

<p><code>zip_get_archive_flag</code> – get status flags for zip</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_get_archive_flag(zip_t *archive, zip_flags_t flag, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_get_archive_flag</code>() function returns if the flag <var>flag</var> is set for the archive <var>archive</var>. The archive flags might have been changed with <code>zip_set_archive_flag</code>(); if <var>flags</var> is set to <code>ZIP_FL_UNCHANGED</code>, the original unchanged flags are tested.</p>
<p>Supported flags are:</p>
<dl> 
<dt><code>ZIP_AFL_CREATE_OR_KEEP_FILE_FOR_EMPTY_ARCHIVE</code></dt> 
<dd>If this flag is cleared, the archive file will be removed if the archive is empty. If it is set, an empty archive will be created, which is not recommended by the zip specification. This flag is always cleared unless explicitly set by the user with zip_set_archive_flag(3).</dd> 
<dt><code>ZIP_AFL_IS_TORRENTZIP</code></dt> 
<dd>The archive is in torrentzip format.</dd> 
<dt><code>ZIP_AFL_RDONLY</code></dt> 
<dd>The archive is read-only.</dd> 
<dt><code>ZIP_AFL_WANT_TORRENTZIP</code></dt> 
<dd>If the flag is set, the archive will be written in torrentzip format. This flag is always cleared unless explicitly set by the user with zip_set_archive_flag(3).</dd>
</dl> <h2>RETURN VALUES</h2>
<p><code>zip_get_archive_flag</code>() returns 1 if <var>flag</var> is set for <var>archive</var>, 0 if not, and -1 if an error occurred.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_set_archive_flag(3)</p> <h2>HISTORY</h2>
<p><code>zip_get_archive_flag</code>() was added in libzip 0.9. In libzip 0.11 the type of <var>flag</var> was changed from <var>int</var> to <var>zip_flags_t m</var> and the type of <var>flags</var> was changed from <var>int</var> to <var>zip_flags_t</var>. <code>ZIP_AFL_CREATE_OR_KEEP_FILE_FOR_EMPTY_ARCHIVE</code>, <code>ZIP_AFL_IS_TORRENTZIP</code>, and <code>ZIP_AFL_WANT_TORRENTZIP</code> were added in libzip 1.10.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
