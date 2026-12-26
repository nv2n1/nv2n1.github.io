---
title: "deb-split(5)"
name: "deb-split"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-split/"
description: "deb-split – Debian multi-part binary package format"
---

<p>deb-split – Debian multi-part binary package format</p> <h2>SYNOPSIS</h2>
<pre><code>filename.deb</code></pre><h2>DESCRIPTION</h2>
<p>The multi-part <b>.deb</b> format is used to split big packages into smaller pieces to ease transport in small media.</p> <h2>FORMAT</h2>
<p>The file is an <b>ar</b> archive with a magic value of <b>!&lt;arch&gt;</b>. The file names might contain a trailing slash (since dpkg 1.15.6).</p>
<p>The <b>ar</b> archive is composed of multiple members in a specific order:</p>
<dl> 
<dt><b>debian-split</b></dt> 
<dd>The first required member contains a series of lines, separated by newlines. Currently eight lines are present:</dd>
</dl> <ul> <li>The format version number, <b>2.1</b> at the time this manual page was written.</li> <li>The package name.</li> <li>The package version.</li> <li>The md5sum of the package.</li> <li>The total size of the package.</li> <li>The maximum part size.</li> <li>The current part number, followed by a slash and the total amount of parts (as in ‘1/10’).</li> <li>The package architecture (since dpkg 1.16.1).</li>
</ul> <p>Programs which read multi-part archives should be prepared for the minor format version number to be increased and additional lines to be present, and should ignore these if this is the case.</p>
<p>If the major format version number has changed, an incompatible change has been made and the program should stop. If it has not, then the program should be able to safely continue, unless it encounters an unexpected member in the archive (except at the end), as described below.</p> <dl> 
<dt><b>data.</b><i>N</i></dt> 
<dd>The second, last required member, where <i>N</i> denotes the part number. It contains the raw part data.</dd>
</dl>
<p>These members must occur in this exact order. Current implementations should ignore any additional members after <b>data.</b><i>N</i>. Further members may be defined in the future, and (if possible) will be placed after these two.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb/">deb</a></b>(5), <b><a href="/docs/linux/man/1-dpkg-split/">dpkg-split</a></b>(1).</p>
