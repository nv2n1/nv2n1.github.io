---
title: "zip_set_archive_flag(3)"
name: "zip_set_archive_flag"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_set_archive_flag/"
description: "zip_set_archive_flag – set zip archive flag"
---

<p><code>zip_set_archive_flag</code> – set zip archive flag</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_set_archive_flag(zip_t *archive, zip_flags_t flag, int value);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_set_archive_flag</code>() function sets the flag <var>flag</var> for the archive <var>archive</var> to the value <var>value</var>.</p>
<p>Supported flags are:</p>
<dl> 
<dt><code>ZIP_AFL_CREATE_OR_KEEP_FILE_FOR_EMPTY_ARCHIVE</code></dt> 
<dd>If this flag is cleared, the archive file will be removed if the archive is empty. If it is set, an empty archive will be created, which is not recommended by the zip specification.</dd> 
<dt><code>ZIP_AFL_RDONLY</code></dt> 
<dd>If this flag is set, no modification to the archive are allowed. This flag can only be cleared if it was manually set with <code>zip_set_archive_flag</code>, not if the archive was opened read-only.</dd> 
<dt><code>ZIP_AFL_WANT_TORRENTZIP</code></dt> 
<dd>If this flag is set, the archive will be written in torrentzip format.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned, and -1 if an error occurred.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_get_archive_flag(3)</p> <h2>HISTORY</h2>
<p><code>zip_set_archive_flag</code>() was added in libzip 0.9. In libzip 0.11 the type of <var>flag</var> was changed from <var>int</var> to <var>zip_flags_t</var>. <code>ZIP_AFL_CREATE_OR_KEEP_FILE_FOR_EMPTY_ARCHIVE</code> and <code>ZIP_AFL_WANT_TORRENTZIP</code> were added in libzip 1.10.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
