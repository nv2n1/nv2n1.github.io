---
title: "deb-old(5)"
name: "deb-old"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-old/"
description: "deb-old – old style Debian binary package format"
---

<p>deb-old – old style Debian binary package format</p> <h2>SYNOPSIS</h2>
<pre><code>filename.deb</code></pre><h2>DESCRIPTION</h2>
<p>The <b>.deb</b> format is the Debian binary package file format. This manual page describes the <b>old</b> format, used before Debian 0.93. Please see <b><a href="/docs/linux/man/5-deb/">deb</a></b>(5) for details of the new format.</p> <h2>FORMAT</h2>
<p>The file is two lines of format information as ASCII text, followed by two concatenated gzipped ustar files.</p>
<p>The first line is the format version number padded to 8 digits, and is <b>0.939000</b> for all old-format archives.</p>
<p>The second line is a decimal string (without leading zeroes) giving the length of the first gzipped tarfile.</p>
<p>Each of these lines is terminated with a single newline character.</p>
<p>The first tarfile contains the package metadata, as a series of ordinary files. The file <b>control</b> must be present, as it contains the package control information.</p>
<p>In some very old archives, the files in the control tarfile may optionally be in a <b>DEBIAN</b> subdirectory. In that case, the <b>DEBIAN</b> subdirectory will be in the control tarfile too, and the control tarfile will have only files in that directory. Optionally the control tarfile may contain an entry for ‘<b>.</b>’, that is, the current directory.</p>
<p>The second gzipped tarfile is the filesystem archive, containing pathnames relative to the root directory of the system to be installed on. The pathnames do not have leading slashes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb/">deb</a></b>(5), <b><a href="/docs/linux/man/5-deb-control/">deb-control</a></b>(5), <b><a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a></b>(1).</p>
