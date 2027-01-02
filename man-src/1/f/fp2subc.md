---
title: "fp2subc(1)"
name: "fp2subc"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fp2subc/"
description: "fp2subc – convert any footprint into a pcb-rnd subcircuit"
---

<p>fp2subc – convert any footprint into a pcb-rnd subcircuit</p> <h2>SYNPOSIS</h2>
<pre><b>fp2subc [</b><i>options</i><b>] </b><i>infile</i><b> [</b><i>outfile</i><b>]</b></pre> <h2>DECSRIPTION</h2>
<p><b>fp2subc</b> executes pcb-rnd in batch mode to load a footprint (typically specified in an alien format) and save it as a native pcb-rnd subcircuit. The script is useful for mass-converting old footprint libraries.</p>
<p>If <i>outfile</i> is not specified, its name is guessed from <i>infile</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--lib</b></dt> 
<dd><i>infile</i> is not a path but a footprint name that should be searched in the library</dd> 
<dt><b>-l</b></dt> 
<dd>same as --lib</dd> 
<dt><b>--pcb-rnd exepath</b></dt> 
<dd>run exepath for invoking pcb-rnd (default is &quot;pcb-rnd&quot;, which depends on $PATH)</dd> 
<dt><b>-p exepath</b></dt> 
<dd>same as --pcb-rnd</dd> 
<dt><b>--debugger exepath</b></dt> 
<dd>insert exepath before pcb-rnd on the command line; useful for running the process e.g. in valgrind</dd> 
<dt><b>-d exepath</b></dt> 
<dd>same as --debugger</dd> 
<dt><b>-c key=val</b></dt> 
<dd>pass on a -c key=val CLI config setting to pcb-rnd; useful for setting up library paths</dd>
</dl>
