---
title: "uclean(1)"
name: "uclean"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uclean/"
description: "uclean – remove redundant files from upstream source packages"
---

<p>uclean – remove redundant files from upstream source packages</p> <h2>SYNOPSIS</h2>
<pre><code>uclean FILE [ NEWFILE... ]</code></pre><h2>DESCRIPTION</h2>
<p>Uclean is an attempt to automate the &quot;cleanup&quot; procedure that can be needed for some package upstream tarballs. It will try to unpack it, remove cruft like CVS directories, .svn directories and forgotten object files. Then it will recreate the tarball, using the highest compression ratio. The resulting file is either stored under the same name (the old one is renamed) or as a new file if you specify it as the last argument.</p> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/svn-buildpackage/</b>()</p>
<p>The svn-buildpackage HOWTO manual</p>
<p><b>svn-inject</b>(1)</p>
<p>puts a Debian source package into Subversion repository</p>
<p><b>svn-upgrade</b>(1)</p>
<p>upgrade source package from a new upstream revision</p>
<p><b><a href="/docs/linux/man/1-svn/">svn</a></b>(1)</p>
<p>Subversion command line client tool</p>
<p><b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1)</p>
<p>Debian source package tools</p>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
<p>Debian package checker</p> <h2>AUTHORS</h2>
<p><b>Eduard Bloch</b></p>
<p>This manual page was written by Eduard Bloch in roff.</p>
<p><b>Goneri Le Bouder</b></p>
<p>Converted manpages to SGML.</p>
<p><b>Neil Williams</b></p>
<p>Converted manpages to DocBook XML and current Debian maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009 Eduard Bloch</p>
