---
title: "xml2stems(1)"
name: "xml2stems"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml2stems/"
description: "xml2stems – Verilator XML to rtlbrowse stems conversion."
---

<p>xml2stems – Verilator XML to rtlbrowse stems conversion.</p> <h2>SYNTAX</h2>
<p>xml2stems [<i>option</i>]... <i>INFILE</i> [<i>OUTFILE</i>]</p> <h2>DESCRIPTION</h2>
<p>Converts Verilator XML AST representation to stems file for use with rtlbrowse. Intended to replace the obsolete vermin, and in the future, advanced tool features may possibly use additional data provided by the Verilator AST. Using &quot;-&quot; as an input filename reads from stdin. Omitting the output filename outputs to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>,<b>--vl_sim</b></dt> 
<dd>Adds TOP hierarchy for Verilator sim. Not necessary for other simulators.</dd> 
<dt><b>-h</b>,<b>--help</b></dt> 
<dd>Display help then exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following is a chain of commands to compile Verilog source and then bring up gtkwave and rtlbrowse together for source code annotation. This assumes the file des.fst was already generated from a prior simulation.</p>
<dl> 
<dt>verilator -Wno-fatal des.v -xml-only --bbox-sys</dt> 
 
<dt>xml2stems obj_dir/Vdes.xml des.stems</dt> 
 
<dt>gtkwave -t des.stems des.fst</dt> 

</dl> <h2>AUTHORS</h2>
<p>Anthony Bybell &lt;bybell@rocketmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-rtlbrowse/">rtlbrowse</a></i>(1) <i><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></i>(1)</p>
