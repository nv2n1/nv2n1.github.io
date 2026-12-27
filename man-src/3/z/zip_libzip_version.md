---
title: "zip_libzip_version(3)"
name: "zip_libzip_version"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_libzip_version/"
description: "zip_libzip_version – return run-time version of library"
---

<p><code>zip_libzip_version</code> – return run-time version of library</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
const char *
zip_libzip_version(void);</code></pre><h2>DESCRIPTION</h2>
<p><code>zip_libzip_version</code> returns the version number of the library as string in the format “$MAJOR.$MINOR.$MICRO$SUFFIX” where <var>$MAJOR</var> is the major version, <var>$MINOR</var> the minor, <var>$MICRO</var> the micro, and <var>$SUFFIX</var> a suffix that's only set for development versions.</p> <h2>SEE ALSO</h2>
<p>libzip(3)</p> <h2>HISTORY</h2>
<p><code>zip_libzip_version</code>() was added in libzip 1.3.1.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
