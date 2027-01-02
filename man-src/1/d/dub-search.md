---
title: "dub-search(1)"
name: "dub-search"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-search/"
description: "dub-search – Search for available packages."
---

<p>dub-search – Search for available packages.</p> <h2>SYNOPSIS</h2>
<pre><code>dub search &lt;package-name&gt; OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>Search all specified providers for matching packages.</p> <h2>OPTIONS</h2> <h3>COMMON OPTIONS</h3>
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
<p><b>dub</b>(1), <b>dub-list</b>(1)</p>
