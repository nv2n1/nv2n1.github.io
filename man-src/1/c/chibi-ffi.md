---
title: "chibi-ffi(1)"
name: "chibi-ffi"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chibi-ffi/"
description: "chibi-ffi – generate C from Scheme stub files"
---

<p>chibi-ffi – generate C from Scheme stub files</p>
 <h2>SYNOPSIS</h2>
<table> <tr> <td><code>chibi-ffi</code></td> <td>[<b>-c</b>] [<b>-f</b> <i>cflags</i>] <i>input.stub</i> [<i>output.c</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>chibi-ffi</b> reads in the C function FFI definitions from an input file and outputs appropriate C wrappers into a file with the same base name and the &quot;.c&quot; extension (unless specified otherwise). You can then compile that C file into a shared library:</p>

<dl> 
 
<dd> <pre>chibi-ffi file.stub
cc -fPIC -shared file.c -lchibi-scheme
    </pre> </dd>
</dl>
<p>If the <b>-c</b> option is specified then <i>chibi-ffi</i> attempts compiling the generated C code for you in one step. In this case, additional flags for the C compiler may be given with the <b>-f</b> option.</p>
<p>The FFI syntax is described in the manual (/usr/share/doc/chibi-scheme/chibi.html, &quot;C FFI&quot; section).</p>
 <h2>AUTHORS</h2>
<p>Alex Shinn</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs <a href="https://github.com/ashinn/chibi-scheme">on Github</a>.</p>
 <h2>SEE ALSO</h2>
<p><b>chibi-scheme</b>(1)</p>
