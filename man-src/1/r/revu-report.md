---
title: "revu-report(1)"
name: "revu-report"
section: "1"
letter: "r"
url: "/docs/linux/man/1-revu-report/"
description: "revu-report – Debian packages reviewing tool"
---

<p>revu-report – Debian packages reviewing tool</p> <h2>SYNOPSIS</h2>
<pre><code>revu-report
[ --help | -h ] [ upstream tarball [ dsc file ] ]</code></pre><h2>DESCRIPTION</h2>
<p>Debian packages reviewing tool.</p>
<p>revu-report is a reviewing tool from the revu-tools package, aimed to helping reviewers of Debian packages in their task. revu-report uses revu-build and revu-orig to generate a full report in the current folder.</p>
<p>Among the informations revu-report gives are:</p>
<dl> 
<dt>•</dt> 
<dd>Whether the package is a Debian-native ;</dd> 
<dt>•</dt> 
<dd>Whether the package contains a usable debian/watch file ;</dd> 
<dt>•</dt> 
<dd>Whether new versions of the program are available, using the debian/watch file with uscan ;</dd> 
<dt>•</dt> 
<dd>Whether the md5 sums of the upstream tarball and the orig.tar.gz are identical, and whether this is normal or not ;</dd> 
<dt>•</dt> 
<dd>Whether there is a diff between the extracted upstream tarball and orig.tar.gz.</dd> 
<dt>•</dt> 
<dd>Whether the package fails to build from source in pbuilder ;</dd> 
<dt>•</dt> 
<dd>Whether lintian and linda are happy with this package ;</dd> 
<dt>•</dt> 
<dd>Whether running <b>debuild -S -sa</b> on this package generates files in the diff outside of debian/.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help | -h</b></dt> 
<dd>Show informations about the program and the usage.</dd> 
<dt><b></b><i>upstream tarball</i></dt> 
<dd>Indicate what file to use as upstream tarball. This is optional since revu-report can download the upstream tarball using debian/watch and/or detect its presence automatically in the folder.</dd> 
<dt><b></b><i>dsc file</i></dt> 
<dd>Indicate what dsc file to use. This is optional since revu-report can detect the dsc file automatically in the folder. Note that this argument can only be given if the tarball was given as first one.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2006 Raphaël Pinson.</p>
<p>This manual page was written by Raphaël Pinson &lt;&lt;raphink@ubuntu.com&gt;&gt; for the Debian system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i>.</p>
