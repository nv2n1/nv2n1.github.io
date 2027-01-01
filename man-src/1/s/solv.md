---
title: "solv(1)"
name: "solv"
section: "1"
letter: "s"
url: "/docs/linux/man/1-solv/"
description: "solv – example package manager based on libsolv"
---

<p>solv – example package manager based on libsolv</p> <h2>SYNOPSIS</h2>
<p>solv install [OPTIONS] PKG...</p><p>solv erase [OPTIONS] PKG...</p><p>solv list [OPTIONS] PKG...</p><p>solv info [OPTIONS] PKG...</p><p>solv search [OPTIONS] STRING...</p><p>solv verify [OPTIONS] PKG...</p><p>solv update [OPTIONS] PKG...</p><p>solv dist-upgrade [OPTIONS] PKG...</p><p>solv repolist [OPTIONS]</p><h2>DESCRIPTION</h2>
<p>The solv tool demos some features of the libsolv library. It is not meant to replace a real package manager, for example it does not cache downloaded packages.</p>
<p><b>--root</b> <i>ROOTDIR</i></p>
<p>Install packages using <i>ROOTDIR</i> as root of the filesystem. This also means that the package database of <i>ROOTDIR</i> will be used.</p>
<p><b>--clean</b></p>
<p>Also get rid of no longer needed packages when erasing, like libraries that have been used by the erased packages.</p>
<p><b>--best</b></p>
<p>Force usage of the best package (normally the one with the highest version) for install and update operations.</p>
<p><b>--testcase</b></p>
<p>Write a testcase after dependency solving.</p>
<p>The following options can be used to filter the packages. If the same option is used multiple times, the result is ORed together.</p>
<p><b>-i</b></p>
<p>Limit the packages to installed ones.</p>
<p><b>-r</b> <i>REPO</i></p>
<p>Limit the packages to the specified repository.</p>
<p><b>--arch</b> <i>ARCHITECTURE</i></p>
<p>Limit the packages to the specified package architecture.</p>
<p><b>--type</b> <i>TYPE</i></p>
<p>Limit the packages to the specified package type.</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
