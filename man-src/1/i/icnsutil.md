---
title: "icnsutil(1)"
name: "icnsutil"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icnsutil/"
description: "icnsutil – Utility to convert between '.iconset' and '.icns' files."
---

<p>icnsutil – Utility to convert between '.iconset' and '.icns' files.</p> <h2>SYNOPSIS</h2>
<pre><code>iconutil -c {icns | iconset} [-o file] file</code></pre><h2>DESCRIPTION</h2>
<p>icnsutil is intended to be a functional clone of the Darwin iconutil, <br/> which converts between '.iconset' and '.icns' files. The tool takes a <br/> single source '.icns' file or '.iconset' and converts it to either a <br/> '.icns' or '.iconset' depending on the value of the -c flag's <br/> argument.</p>
<p> <br/> It is possible to specify the name of the output file by passing the <br/> file path as the argument to the -o flag. If -o is not set iconutil <br/> will write converted '.icns' file or '.iconset' to the same directory <br/> as the source file using the same file name with the correct extension <br/> for the output type.</p> <h2>AUTHOR</h2>
<p>Written by Mathew Eis</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2012 Mathew Eis <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
