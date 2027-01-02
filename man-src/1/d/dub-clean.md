---
title: "dub-clean(1)"
name: "dub-clean"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-clean/"
description: "dub-clean – Removes intermediate build files and cached build results"
---

<p>dub-clean – Removes intermediate build files and cached build results</p> <h2>SYNOPSIS</h2>
<pre><code>dub clean [&lt;package&gt;] OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>This command removes any cached build files of the given package(s). The final target file, as well as any copyFiles are currently not removed.</p>
<p>Without arguments, the package in the current working directory will be cleaned.</p> <h2>OPTIONS</h2>
<p><b>--all-packages</b></p>
<p>Cleans up *all* known packages (dub list)</p> <h3>COMMON OPTIONS</h3>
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
<p><b>dub</b>(1), <b>dub-clean-caches</b>(1), <b>dub-remove</b>(1)</p>
