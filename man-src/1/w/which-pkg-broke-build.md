---
title: "which-pkg-broke-build(1)"
name: "which-pkg-broke-build"
section: "1"
letter: "w"
url: "/docs/linux/man/1-which-pkg-broke-build/"
description: "which-pkg-broke-build – find which package might have broken another package's build"
---

<p>which-pkg-broke-build – find which package might have broken another package's build</p> <h2>SYNOPSIS</h2>
<pre><code>which-pkg-broke-build [.]
which-pkg-broke-build &lt;source-directory&gt;
which-pkg-broke-build &lt;source-package&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>which-pkg-broke-build</b> program will retrieve a list of all (recursive) build-dependencies of the named package sorted by the time they were installed on the system (as determined from the mtime information of <b>/var/lib/dpkg/info/*.list</b> .</p>
<p>This tool allows a package developer to obtain information that might correlate installation of package build-dependencies with a package build breakage in order to find which build-dependency update might be responsible for the breakage.</p>
 <h2>PARAMETERS</h2>
<p>If there's a parameter and it's an existing directory, <b>which-pkg-broke-build</b> assumes that this is an unpacked Debian source package and looks for its build-dependencies.</p>
<p>If there's a parameter and it's not an existing directory, <b>which-pkg-broke-build</b> assumes that it's a source package name and looks for that source package's build-dependencies.</p>
<p>If there's no parameter, <b>which-pkg-broke-build</b> assumes that the current directory contains an unpacked Debian source package and looks for its build-dependencies.</p>
 <h2>BUGS</h2>
<p><b>which-pkg-broke-build</b> is horribly slow and inefficient as it calls <b>which-pkg-broke</b> once for each explicit build-dependency (and once for the package build-essential). It hence checks packages which are dependencies of multiple explicit build-dependencies also multiple times.</p>
 <h2>SEE ALSO</h2>
<p><b>which-pkg-broke(1)</b></p>
 <h2>AUTHOR</h2>
<p><b>which-pkg-broke-build</b> was written by Axel Beckert &lt;abe@debian.org&gt;</p>
