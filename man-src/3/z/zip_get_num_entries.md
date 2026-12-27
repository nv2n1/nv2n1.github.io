---
title: "zip_get_num_entries(3)"
name: "zip_get_num_entries"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_get_num_entries/"
description: "zip_get_num_entries – get number of entries in archive"
---

<p><code>zip_get_num_entries</code> – get number of entries in archive</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int64_t
zip_get_num_entries(zip_t *archive, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_get_num_entries</code>() function returns the number of entries in <var>archive</var>. Entries are all files that are present in the original archive or that were added while the archive is open. This includes deleted files, since indices are not renumbered until the archive is closed. (This allows one to refer to deleted files, e. g. to undelete them.)</p>
<p>If <var>flags</var> is set to <code>ZIP_FL_UNCHANGED</code>, the original number of files is returned.</p> <h2>RETURN VALUES</h2>
<p><code>zip_get_num_entries</code>() returns the number of entries in the zip archive, or -1 if <var>archive</var> is <code>NULL</code>.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_fopen_index(3), zip_stat_index(3)</p> <h2>HISTORY</h2>
<p><code>zip_get_num_entries</code>() was added in libzip 0.10. In libzip 0.11 the return type was changed from <var>zip_uint64_t</var> to <var>zip_int64_t</var>. In libzip 0.11 the type of <var>flags</var> was changed from <var>int</var> to <var>zip_flags_t</var>.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
