---
title: "dpkg-genbuilddeps(1)"
name: "dpkg-genbuilddeps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-genbuilddeps/"
description: "dpkg-genbuilddeps – generate a list of packages used to build this package"
---

<p>dpkg-genbuilddeps – generate a list of packages used to build this package</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-genbuilddeps [arg ...]</code></pre><h2>DESCRIPTION</h2>
<p>This program is a wrapper around <b>dpkg-depcheck</b>(1). It should be run from the top of a Debian build tree. It calls <b>dpkg-buildpackage</b> with any arguments given on the command line, and by tracing the execution of this, it determines which non-essential packages were used during the package building. This can be useful in determining what the <i>Build-Depends</i> control fields should contain. It does not determine which packages were used for the arch independent parts of the build and which for the arch dependent parts, not does it attempt to determine which versions of packages are required. It should be able to run under <b>fakeroot</b> rather than being run as root, as <b>fakeroot dpkg-genbuilddeps</b>, or <b>dpkg-genbuilddeps -rfakeroot</b>.</p>
<p>This program requires the build-essential package to be installed. If it is not, please use <b>dpkg-depcheck</b> directly, with a command such as</p>
<pre>  dpkg-depcheck --all dpkg-buildpackage -us -uc -b -rfakeroot ...</pre><p>All this program itself does is essentially to run the command:</p><pre>  dpkg-depcheck -b dpkg-buildpackage -us -uc -b -rfakeroot [arg ...]</pre> <h2>SEE ALSO</h2>
<p><b>dpkg-depcheck</b>(1), <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1)</p>
<p><b>The Debian Policy Manual,</b> sections on Build-Depends etc.</p> <h2>AUTHOR</h2>
<p>The original <b>dpkg-genbuilddeps</b> was written by Ben Collins &lt;bcollins@debian.org&gt;. The current version is a simple wrapper around <b>dpkg-depcheck</b> written by Bill Allombert &lt;ballombe@debian.org&gt;. This manual page was written by Julian Gilbey &lt;jdg@debian.org&gt;.</p>
