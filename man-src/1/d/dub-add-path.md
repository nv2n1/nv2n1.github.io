---
title: "dub-add-path(1)"
name: "dub-add-path"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-add-path/"
description: "dub-add-path – Adds a default package search path"
---

<p>dub-add-path – Adds a default package search path</p> <h2>SYNOPSIS</h2>
<pre><code>dub add-path &lt;path&gt; OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>Adds a default package search path. All direct sub folders of this path will be searched for package descriptions and will be made available as packages. Using this command has the equivalent effect as calling 'dub add-local' on each of the sub folders manually.</p>

<p>Any packages registered using add-path will be preferred over packages downloaded from the package registry when searching for dependencies during a build operation.</p>

<p>The version of the packages will be determined by one of the following:</p>
<p> <br/> - For GIT working copies, the last tag (git describe) is used to determine the version</p>
<p> <br/> - If the package contains a &quot;version&quot; field in the package description, this is used</p>
<p> <br/> - If neither of those apply, &quot;~master&quot; is assumed</p> <h2>OPTIONS</h2>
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
<p><b>dub</b>(1), <b>dub-remove-path</b>(1)</p>
