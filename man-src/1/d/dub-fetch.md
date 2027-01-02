---
title: "dub-fetch(1)"
name: "dub-fetch"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-fetch/"
description: "dub-fetch – Explicitly retrieves and caches packages"
---

<p>dub-fetch – Explicitly retrieves and caches packages</p> <h2>SYNOPSIS</h2>
<pre><code>dub fetch &lt;package&gt;[@&lt;version-spec&gt;] OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>When run with one or more arguments, regardless of the location it is run in,</p>
<p>it will fetch the packages matching the argument(s).</p>
<p>Examples:</p>
<p>$ dub fetch vibe-d</p>
<p>$ dub fetch vibe-d@v0.9.0 --cache=local --recursive</p>

<p>When run in a project with no arguments, it will fetch all dependencies for that project.</p>
<p>If the project doesn't have set dependencies (no 'dub.selections.json'), it will also perform dependency resolution.</p>
<p>Example:</p>
<p>$ cd myProject &amp;&amp; dub fetch</p>

<p>Note that the 'build', 'run', and any other command that need packages will automatically perform fetch,</p>
<p>hence it is not generally necessary to run this command before any other.</p> <h2>OPTIONS</h2>
<p><b>-r</b>, <b>--recursive</b></p>
<p>Also fetches dependencies of specified packages</p>
<p><b>--version</b>=<i>VALUE</i></p>
<p>Use the specified version/branch instead of the latest available match The remove command also accepts &quot;*&quot; here as a wildcard to remove all versions of the package from the specified location</p>
<p><b>--force-remove</b></p>
<p>Deprecated option that does nothing</p> <h3>COMMON OPTIONS</h3>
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
<p><b>dub</b>(1), <b>dub-add</b>(1)</p>
