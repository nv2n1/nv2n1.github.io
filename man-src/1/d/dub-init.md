---
title: "dub-init(1)"
name: "dub-init"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-init/"
description: "dub-init – Initializes an empty package skeleton"
---

<p>dub-init – Initializes an empty package skeleton</p> <h2>SYNOPSIS</h2>
<pre><code>dub init [&lt;directory&gt; [&lt;dependency&gt;...]] OPTIONS... [-- &lt;application arguments...&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Initializes an empty package of the specified type in the given directory.</p>
<p>By default, the current working directory is used.</p>

<p>Custom templates can be defined by packages by providing a sub-package called &quot;init-exec&quot;. No default source files are added in this case.</p>
<p>The &quot;init-exec&quot; sub-package is compiled and executed inside the destination folder after the base project directory has been created.</p>
<p>Free arguments &quot;dub init -t custom -- free args&quot; are passed into the &quot;init-exec&quot; sub-package as app arguments.</p> <h2>OPTIONS</h2>
<p><b>-t</b>, <b>--type</b>=<i>VALUE</i></p>
<p>Set the type of project to generate. Available types:</p><p>minimal - simple &quot;hello world&quot; project (default) vibe.d - minimal HTTP server based on vibe.d deimos - skeleton for C header bindings custom - custom project provided by dub package</p> <p><b>-f</b>, <b>--format</b>=<i>VALUE</i></p>
<p>Sets the format to use for the package description file. Possible values:
<br/> json (default), sdl</p>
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
<p><b>dub</b>(1), <b>dub-add</b>(1), <b>dub-convert</b>(1)</p>
