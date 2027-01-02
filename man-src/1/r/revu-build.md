---
title: "revu-build(1)"
name: "revu-build"
section: "1"
letter: "r"
url: "/docs/linux/man/1-revu-build/"
description: "revu-build – Debian packages reviewing tool"
---

<p>revu-build – Debian packages reviewing tool</p> <h2>SYNOPSIS</h2>
<pre><code>revu-build
[ --help | -h ] [ dsc file ]</code></pre><h2>DESCRIPTION</h2>
<p>Debian packages reviewing tool.</p>
<p>revu-build is a reviewing tool from the revu-tools package, aimed to helping reviewers of Debian packages in their task. revu-build achieves a series of build tests using pbuilder, lintian and linda. It returns a series of reports in the current folder that can be used by revu-report to generate a full report.</p>
<p>Among the informations revu-build gives are:</p>
<dl> 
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
<dt><b></b><i>dsc file</i></dt> 
<dd>Indicate what dsc file to use. This is optional since revu-build can detect the dsc file automatically in the folder.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2006 Raphaël Pinson.</p>
<p>This manual page was written by Raphaël Pinson &lt;&lt;raphink@ubuntu.com&gt;&gt; for the Debian system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i>.</p>
