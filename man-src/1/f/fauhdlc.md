---
title: "fauhdlc(1)"
name: "fauhdlc"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fauhdlc/"
description: "fauhdlc – Compile VHDL files to intermediate code."
---

<p>fauhdlc – Compile VHDL files to intermediate code.</p> <h2>SYNOPSIS</h2>
<pre><code>fauhdlc [flags] [ --output filename ] [ --c-output filename ] [ --lib library [ vhdl-file ]...] { vhdl-file ...}</code></pre><h2>DESCRIPTION</h2>
<p><b>fauhdlc</b> is a VHDL compiler, that will output intermediate code or C-code. It supports a subset of the VHDL 2000 standard.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p>
<p><b>-o</b>, <b>--output</b> <i>output-file</i></p>
<p>Output intermediate code into <i>output-file</i>.</p>
<p><b>-l</b>, <b>--lib</b> <i>library-name</i></p>
<p>Put the following VHDL-files into the library with name <i>library-name</i>. If no <b>--lib</b> is present, all files will be put into the library &quot;work&quot;.</p>
<p><b>-f</b>, <b>--freestanding</b></p>
<p>Do not preload any library except std.vhdl. By default, <b>fauhdlc</b> will preload common libraries (currently only std_logic_1164) in the appropriate library namespace. The <b>--freestanding</b> prevents this behaviour, for example if you want to override the implementation of such a library.</p>
<p><b>-Werror</b></p>
<p>Treat warnings as errors.</p>
<p><b>-p</b>, <b>--parse-only</b></p>
<p>Stop with compilation after parsing the source file(s). Mainly useful for debugging the compiler.</p>
<p><b>-d</b>, <b>--dot-parse</b> <i>dot-file</i></p>
<p>Output the raw syntax tree into <i>dot-file</i>, which can be used with the GraphViz tools.</p>
<p><b>-c</b>, <b>--dot-const</b> <i>dot-file</i></p>
<p>Output the syntax tree that exists after performing constant folding into <i>dot-file</i>, which can be used with the GraphViz tools.</p>
<p><b>-C</b>, <b>--c-output</b> <i>c-file</i></p>
<p>Generate output as a C file <i>c-file</i>, that can be compiled with a C-compiler, e.g. <b>gcc</b>. This option is yet experimental.</p> <h2>SEE ALSO</h2>
<p><b>fauhdli</b>(1)</p> <h2>CONTACT</h2>
<p>Please report all bugs to FAUmachine Team &lt;info@faumachine.org&gt;. <b>FAUmachine/fauhdlc Homepage</b>[1].</p> <h2>AUTHOR</h2>
<p><b>FAUmachine Team</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2010 FAUmachine Team. Developed at Friedrich Alexander University Erlangen-Nuremberg. <br/>
</p>
<p>FAUhdlc comes with ABSOLUTELY NO WARRANTY. FAUhdlc is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. See COPYING for details.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>FAUmachine/fauhdlc Homepage</dd>
</dl>
<p>http://www.faumachine.org</p>
