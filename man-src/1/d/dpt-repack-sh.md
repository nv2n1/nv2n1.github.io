---
title: "dpt-repack.sh(1)"
name: "dpt-repack-sh"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-repack-sh/"
description: "dpt-repack.sh – repackaging helper (deprecated)"
---

<p>dpt-repack.sh – repackaging helper (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>dpt repack.sh --upstream-version version downloaded-file</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt repack.sh</b> helps creating repackaged tarballs, suitable for feeding into <b><a href="/docs/linux/man/1-dpkg-source/">dpkg-source</a></b>(1). This command is deprecated in favor of the functionality provided by <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1) in conjunction with the <b>Files-Excluded</b> stanza in <i>debian/copyright</i>.</p>
<p>Work is commenced in three stages:</p>
<ul> <li><b>dpt repack.sh</b> unpacks the provided upstream tarball.</li> <li><i>debian/repack.local</i> is sourced to remove unsuitable content.</li> <li><b>dpt repack.sh</b> packs the sources again, under a suitable file name in the form &quot;package_ver.orig.tar.gz&quot; (suffix depending on initial compression).</li>
</ul>
<p><b>dpt repack.sh</b> invokes <i>debian/repack.local</i> in an environment where <b>rm</b> and <b>mv</b> are replaced with functions that reflect the operations in the <i>MANIFEST</i> file, if present.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1), <b><a href="/docs/linux/man/1-mk-origtargz/">mk-origtargz</a></b>(1)</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009, Ryan Niebur ryan@debian.org</p>
<p>Copyright 2009-2023, gregor herrmann gregoa@debian.org</p>
<p>This program is free software and can be distributed under the same terms as Perl.</p>
