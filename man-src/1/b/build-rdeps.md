---
title: "build-rdeps(1)"
name: "build-rdeps"
section: "1"
letter: "b"
url: "/docs/linux/man/1-build-rdeps/"
description: "build-rdeps – find packages that depend on a specific package to build (reverse build depends)"
---

<p>build-rdeps – find packages that depend on a specific package to build (reverse build depends)</p> <h2>SYNOPSIS</h2>
<pre><code>build-rdeps package [package ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>build-rdeps</b> searches for all source packages that build-depend on any of the specified binary packages.</p>
<p>The default behaviour is to just `grep` for the given dependencies in the Build-Depends field of apt's Sources files.</p>
<p>If the package dose-extra &gt;= 4.0 is installed, then a more complete reverse build dependency computation is carried out. In particular, with <b>dose-extra</b> installed, <b>build-rdeps</b> will find transitive reverse dependencies, respect architecture and build profile restrictions, take Provides relationships, Conflicts, Pre-Depends, Build-Depends-Arch and versioned dependencies into account and correctly resolve multiarch relationships for crossbuild reverse dependency resolution. This tends to be a slow process due to the complexity of the package interdependencies. If you need to find the reverse dependencies of more than one binary package, consider supplying all binary packages as additional arguments instead of calling <b>build-rdeps</b> multiple times.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b>, <b>--update</b></dt> 
<dd>Run apt-get update before searching for build-depends.</dd> 
<dt><b>-s</b>, <b>--sudo</b></dt> 
<dd>Use sudo when running apt-get update. Has no effect if -u is omitted.</dd> 
<dt><b>--distribution</b></dt> 
<dd>Select another distribution, which is searched for build-depends.</dd> 
<dt><b>--only-main</b></dt> 
<dd>Ignore contrib, non-free and non-free-firmware.</dd> 
<dt><b>--only-devel</b></dt> 
<dd>Consider only development distributions (e.g. unstable, sid).</dd> 
<dt><b>--exclude-component</b></dt> 
<dd>Ignore the given component (e.g. main, contrib, non-free, non-free-firmware).</dd> 
<dt><b>--origin</b></dt> 
<dd>Restrict the search to only the specified origin (such as &quot;Debian&quot;).</dd> 
<dt><b>-m</b>, <b>--print-maintainer</b></dt> 
<dd>Print the value of the maintainer field for each package.</dd> 
<dt><b>--host-arch</b></dt> 
<dd>Explicitly set the host architecture. The default is the value of `dpkg-architecture -qDEB_HOST_ARCH`. This option only works if dose-extra &gt;= 4.0 is installed.</dd> 
<dt><b>--build-arch</b></dt> 
<dd>Explicitly set the build architecture. The default is the value of `dpkg-architecture -qDEB_BUILD_ARCH`. This option only works if dose-extra &gt;= 4.0 is installed.</dd> 
<dt><b>--no-arch-all</b>, <b>--no-arch-any</b></dt> 
<dd>Ignore Build-Depends-Indep or Build-Depends-Arch while looking for reverse dependencies.</dd> 
<dt><b>--no-ftbfs</b></dt> 
<dd>Do not output source packages which have open FTBFS bugs in the selected distribution. This functionality uses the <b>debftbfs</b> utility.</dd> 
<dt><b>--old</b></dt> 
<dd>Force the old simple behaviour without dose-ceve support even if dose-extra &gt;= 4.0 is installed. (This tends to be faster.) <p>Notice, that the old behaviour only finds direct dependencies, ignores virtual dependencies, does not find transitive dependencies and does not take version relationships, architecture restrictions, build profiles or multiarch relationships into account.</p> </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print meta information (header, counter). Making it easier to use in scripts.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Run the debug mode</dd> 
<dt><b>--help</b></dt> 
<dd>Show the usage information.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version information.</dd>
</dl> <h2>REQUIREMENTS</h2>
<p>The tool requires apt Sources files to be around for the checked components. In the default case this means that in /var/lib/apt/lists files need to be around for main, contrib, non-free and non-free-firmware.</p>
<p>In practice this means one needs to add one deb-src line for each component, e.g.</p>
<p>deb-src http://&lt;mirror&gt;/debian &lt;dist&gt; main contrib non-free non-free-firmware</p>
<p>and run apt-get update afterwards or use the update option of this tool.</p> <h2>LICENSE</h2>
<p>This code is copyright by Patrick Schoenfeld &lt;schoenfeld@debian.org&gt;, all rights reserved. This program comes with ABSOLUTELEY NO WARRANTY. You are free to redistribute this code under the terms of the GNU General Public License, version 2 or later.</p> <h2>AUTHOR</h2>
<p>Patrick Schoenfeld &lt;schoenfeld@debian.org&gt;</p>
