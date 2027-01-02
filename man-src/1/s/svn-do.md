---
title: "svn-do(1)"
name: "svn-do"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svn-do/"
description: "svn-do – export a source and run a command inside the source."
---

<p>svn-do – export a source and run a command inside the source.</p> <h2>SYNOPSIS</h2>
<pre><code>svn-do COMMAND</code></pre><h2>DESCRIPTION</h2>
<p><b>svn-do</b> will use <b>svn-buildpackage</b> to export a source, run a command inside the exported source and, if the command succeeds, copy back the debian/ tree</p> <h2>EXAMPLES</h2>
<p>clean the tree (useful if this requires the full source tree)</p>
 <pre>$ svn-do debclean
I: Exporting source tree via svn-buildpackage...
[...]
I: Running command: debclean
[...]
I: Copying back the debian/ tree...
'debian/control' -&gt; 'path/package/debian/control'
    </pre> <p>use <b>quilt</b> to refresh a patch</p>
 <pre>$ QUILT_PATCHES=debian/patches svn-do \
 sh -c &quot;quilt push 002_static-linking-dont-build-perf.patch; \
 quilt refresh&quot;
[...]
I: Copying back the debian/ tree...
[...]
'debian/patches/002_static-linking-dont-build-perf.patch' -&gt;
'/path/package/debian/patches/002_static-linking-dont-build-perf.patch'
     </pre> <p>Start a source editing session and decide later not to copy back the debian/ tree</p>
 <pre>$ svn-do $SHELL
[...]
I: Running command: /bin/zsh
% exit 1
E: command exited with 1; not copying back the debian/ tree.
    </pre> <h2>SEE ALSO</h2>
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
