---
title: "dub-convert(1)"
name: "dub-convert"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dub-convert/"
description: "dub-convert – Converts the file format of the package recipe."
---

<p>dub-convert – Converts the file format of the package recipe.</p> <h2>SYNOPSIS</h2>
<pre><code>dub convert OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>This command will convert between JSON and SDLang formatted package recipe files.</p>

<p>Warning: Beware that any formatting and comments within the package recipe will get lost in the conversion process.</p> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--format</b>=<i>VALUE</i></p>
<p>Specifies the target package recipe format. Possible values:
<br/> json, sdl</p>
<p><b>-s</b>, <b>--stdout</b></p>
<p>Outputs the converted package recipe to stdout instead of writing to disk.</p> <h3>COMMON OPTIONS</h3>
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
<p><b>dub</b>(1), <b>dub-add</b>(1), <b>dub-init</b>(1)</p>
