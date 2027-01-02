---
title: "dub-add(1)"
name: "dub-add"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-add/"
description: "dub-add – Adds dependencies to the package file."
---

<p>dub-add – Adds dependencies to the package file.</p> <h2>SYNOPSIS</h2>
<pre><code>dub add &lt;package&gt;[@&lt;version-spec&gt;] [&lt;packages...&gt;] OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>Adds &lt;packages&gt; as dependencies.</p>

<p>Running &quot;dub add &lt;package&gt;&quot; is the same as adding &lt;package&gt; to the &quot;dependencies&quot; section in dub.json/dub.sdl.</p>
<p>If no version is specified for one of the packages, dub will query the registry for the latest version.</p> <h2>OPTIONS</h2> <h3>COMMON OPTIONS</h3>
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
<p><b>dub</b>(1), <b>dub-convert</b>(1), <b>dub-fetch</b>(1), <b>dub-init</b>(1)</p>
