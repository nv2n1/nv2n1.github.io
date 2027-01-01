---
title: "deb2solv(1)"
name: "deb2solv"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deb2solv/"
description: "deb2solv – convert one or more Debian package files into a solv file"
---

<p>deb2solv – convert one or more Debian package files into a solv file</p> <h2>SYNOPSIS</h2>
<pre><code>deb2solv [OPTIONS] PKG1.deb ...</code></pre><h2>DESCRIPTION</h2>
<p>The deb2solv tool converts the meta data from one or more Debian packages into the solv file written to standard output.</p>
<p><b>-m</b> <i>MANIFESTFILE</i></p>
<p>Read the rpm file names from the specified <i>MANIFESTFILE</i>. You can use <b>-</b> to read the manifest from standard input.</p>
<p><b>-0</b></p>
<p>Use a null byte as line terminator for manifest files instead of a newline. This is useful if the file names can contain newlines. See also the <b>-print0</b> option in <b>find</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-deb/">deb</a>(5), <a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
