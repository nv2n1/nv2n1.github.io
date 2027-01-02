---
title: "dub-remove-local(1)"
name: "dub-remove-local"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-remove-local/"
description: "dub-remove-local – Removes a local package directory"
---

<p>dub-remove-local – Removes a local package directory</p> <h2>SYNOPSIS</h2>
<pre><code>dub remove-local &lt;path&gt; OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>Removes a local package directory</p> <h2>OPTIONS</h2>
<p><b>--system</b></p>
<p>DEPRECATED: Use --cache=system instead</p> <h3>COMMON OPTIONS</h3>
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
<p><b>dub</b>(1), <b>dub-add-local</b>(1)</p>
