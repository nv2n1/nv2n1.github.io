---
title: "dub-remove(1)"
name: "dub-remove"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-remove/"
description: "dub-remove – Removes a cached package"
---

<p>dub-remove – Removes a cached package</p> <h2>SYNOPSIS</h2>
<pre><code>dub remove &lt;package&gt;[@&lt;version-spec&gt;] OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>Removes a package that is cached on the local system.</p> <h2>OPTIONS</h2>
<p><b>--version</b>=<i>VALUE</i></p>
<p>Use the specified version/branch instead of the latest available match The remove command also accepts &quot;*&quot; here as a wildcard to remove all versions of the package from the specified location</p>
<p><b>--force-remove</b></p>
<p>Deprecated option that does nothing</p>
<p><b>-n</b>, <b>--non-interactive</b></p>
<p>Don't enter interactive mode.</p> <h3>COMMON OPTIONS</h3>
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
<p><b>dub</b>(1), <b>dub-clean</b>(1), <b>dub-clean-caches</b>(1)</p>
