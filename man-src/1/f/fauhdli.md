---
title: "fauhdli(1)"
name: "fauhdli"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fauhdli/"
description: "fauhdli – Interprete intermediate code that was generated from fauhdlc."
---

<p>fauhdli – Interprete intermediate code that was generated from <b>fauhdlc</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>fauhdli [ --debug ] { --simulate top-entity } [ --output vcd-file ] [ --trace entity ...] { input-file }</code></pre><h2>DESCRIPTION</h2>
<p><b>fauhdli</b> is an interpreter for the intermediate code files that result from the VHDL compiler <b>fauhdlc</b>.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Enable debugging, which will print out line numbers for each intermediate code line that is processed.</p>
<p><b>-s</b>, <b>--simulate</b> <i>top-entity</i></p>
<p>Use <i>top-entity</i> as start of the simulation, e.g.&quot;work:test_bench&quot;.</p>
<p><b>-o</b>, <b>--output</b> <i>vcd-file</i></p>
<p>Output the signal changes into <i>vcd-file</i>. The result can be viewed with <b>gtkwave</b>.</p>
<p><b>-t</b>, <b>--trace</b> <i>entity</i></p>
<p>Trace all signals in <i>entity</i>. Use in conjunction with <b>-o</b>. May be specified more than once.</p> <h2>SEE ALSO</h2>
<p><b>fauhdlc</b>(1)</p> <h2>CONTACT</h2>
<p>Please report all bugs to FAUmachine Team &lt;info@faumachine.org&gt;. <b>FAUmachine/fauhdlc Homepage</b>[1].</p> <h2>AUTHOR</h2>
<p><b>FAUmachine Team</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009 FAUmachine Team Developed at Friedrich Alexander University Erlangen-Nuremberg. <br/>
</p>
<p>FAUhdlc comes with ABSOLUTELY NO WARRANTY. FAUhdlc is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. See COPYING for details.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>FAUmachine/fauhdlc Homepage</dd>
</dl>
<p>http://www.faumachine.org</p>
