---
title: "dub-add-local(1)"
name: "dub-add-local"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-add-local/"
description: "dub-add-local – Adds a local package directory (e.g. a git repository)"
---

<p>dub-add-local – Adds a local package directory (e.g. a git repository)</p> <h2>SYNOPSIS</h2>
<pre><code>dub add-local &lt;path&gt; [&lt;version&gt;] OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>Adds a local package directory to be used during dependency resolution. This command is useful for registering local packages, such as GIT working copies, that are either not available in the package registry, or are supposed to be overwritten.</p>

<p>The version of the package is either determined automatically (see the &quot;add-path&quot; command, or can be explicitly overwritten by passing a version on the command line.</p>

<p>See 'dub add-path -h' for a way to register multiple local packages at once.</p> <h2>OPTIONS</h2>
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
<p><b>dub</b>(1), <b>dub-remove-local</b>(1)</p>
