---
title: "dub-upgrade(1)"
name: "dub-upgrade"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-upgrade/"
description: "dub-upgrade – Forces an upgrade of the dependencies"
---

<p>dub-upgrade – Forces an upgrade of the dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>dub upgrade [&lt;packages...&gt;] OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>Upgrades all dependencies of the package by querying the package registry(ies) for new versions.</p>

<p>This will update the versions stored in the selections file (dub.selections.json) accordingly.</p>

<p>If one or more package names are specified, only those dependencies will be upgraded. Otherwise all direct and indirect dependencies of the root package will get upgraded.</p> <h2>OPTIONS</h2>
<p><b>--prerelease</b></p>
<p>Uses the latest pre-release version, even if release versions are available</p>
<p><b>-s</b>, <b>--sub-packages</b></p>
<p>Also upgrades dependencies of all directory based sub packages</p>
<p><b>--verify</b></p>
<p>Updates the project and performs a build. If successful, rewrites the selected versions file &lt;to be implemented&gt;.</p>
<p><b>--dry-run</b></p>
<p>Only print what would be upgraded, but don't actually upgrade anything.</p>
<p><b>--missing-only</b></p>
<p>Performs an upgrade only for dependencies that don't yet have a version selected. This is also done automatically before each build.</p>
<p><b>--force-remove</b></p>
<p>Deprecated option that does nothing.</p> <h3>COMMON OPTIONS</h3>
<p>See <b>dub</b>(1)</p> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>DUB succeeded</dd> 
<dt><b>1</b></dt> 
<dd>usage errors, unknown command line flags</dd> 
<dt><b>2</b></dt> 
<dd>package not found, package failed to load, miscellaneous error</dd>
</dl> <h2>FILES</h2>
<p><i>dub.sdl</i>, <i>dub.json</i></p> <h2>AUTHOR</h2>
<p>Copyright (c) 1999-2018 by The D Language Foundation</p> <h2>ONLINE DOCUMENTATION</h2>
<p>http://code.dlang.org/docs/commandline</p> <h2>SEE ALSO</h2>
<p><b>dub</b>(1)</p>
