---
title: "archpkgs2solv(1)"
name: "archpkgs2solv"
section: "1"
letter: "a"
url: "/docs/linux/man/1-archpkgs2solv/"
description: "archpkgs2solv – convert one or more Arch package files into a solv file"
---

<p>archpkgs2solv – convert one or more Arch package files into a solv file</p> <h2>SYNOPSIS</h2>
<pre><code>archpkgs2solv [OPTIONS] PKG1.pkg.xz ...</code></pre><h2>DESCRIPTION</h2>
<p>The archpkgs2solv tool converts the meta data from one or more Arch Linux packages into the solv file written to standard output.</p>
<p><b>-m</b> <i>MANIFESTFILE</i></p>
<p>Read the rpm file names from the specified <i>MANIFESTFILE</i>. You can use <b>-</b> to read the manifest from standard input.</p>
<p><b>-0</b></p>
<p>Use a null byte as line terminator for manifest files instead of a newline. This is useful if the file names can contain newlines. See also the <b>-print0</b> option in <b>find</b>.</p> <h2>SEE ALSO</h2>
<p>pacman(8)</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
