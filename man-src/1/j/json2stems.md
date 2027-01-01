---
title: "json2stems(1)"
name: "json2stems"
section: "1"
letter: "j"
url: "/docs/linux/man/1-json2stems/"
description: "json2stems – Verilator JSON to rtlbrowse stems conversion."
---

<p>json2stems – Verilator JSON to rtlbrowse stems conversion.</p> <h2>SYNTAX</h2>
<p>json2stems <i>METAINFILE</i> <i>TREEINFILE</i> <i>OUTFILE</i></p> <h2>DESCRIPTION</h2>
<p>Converts Verilator JSON AST representation to stems file for use with rtlbrowse. Intended to replace the obsolete xml2stems(1), and in the future, advanced tool features may possibly use additional data provided by the Verilator AST.</p> <h2>EXAMPLES</h2>
<p>The following is a chain of commands to compile Verilog source and then bring up gtkwave and rtlbrowse together for source code annotation. This assumes the file des.fst was already generated from a prior simulation.</p>
<dl> 
<dt>verilator -Wno-fatal des.v -json-only --bbox-sys</dt> 
 
<dt>json2stems obj_dir/Vdes.tree.meta.json obj_dir/Vdes.tree.json des.stems</dt> 
 
<dt>gtkwave -t des.stems des.fst</dt> 

</dl> <h2>AUTHORS</h2>
<p>Leon Wandruschka &lt;leon.wandruschka@outlook.com&gt;</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-rtlbrowse/">rtlbrowse</a></i>(1) <i>xml2stems</i>(1) <i><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></i>(1)</p>
