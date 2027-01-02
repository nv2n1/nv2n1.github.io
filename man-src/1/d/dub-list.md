---
title: "dub-list(1)"
name: "dub-list"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-list/"
description: "dub-list – Prints a list of all or selected local packages dub is aware of"
---

<p>dub-list – Prints a list of all or selected local packages dub is aware of</p> <h2>SYNOPSIS</h2>
<pre><code>dub list [&lt;package&gt;[@&lt;version-spec&gt;]] OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>Prints a list of all or selected local packages. This includes all cached packages (user or system wide), all packages in the package search paths (&quot;dub add-path&quot;) and all manually registered packages (&quot;dub add-local&quot;). If a package (and optionally a version spec) is specified, only matching packages are shown.</p> <h2>OPTIONS</h2> <h3>COMMON OPTIONS</h3>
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
<p><b>dub</b>(1), <b>dub-search</b>(1)</p>
