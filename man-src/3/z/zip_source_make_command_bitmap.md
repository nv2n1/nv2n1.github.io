---
title: "zip_source_make_command_bitmap(3)"
name: "zip_source_make_command_bitmap"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_make_command_bitmap/"
description: "zip_source_make_command_bitmap – create bitmap of supported source operations"
---

<p><code>zip_source_make_command_bitmap</code> – create bitmap of supported source operations</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int64_t
zip_source_make_command_bitmap(zip_source_cmd_t command, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_source_make_command_bitmap</code>() function returns a bitmap of source commands suitable as return value for <code>ZIP_SOURCE_SUPPORTS</code>. It includes all the commands from the argument list, which must be terminated by -1.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_source_function(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_make_command_bitmap</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
