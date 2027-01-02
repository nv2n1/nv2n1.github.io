---
title: "icetime(1)"
name: "icetime"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icetime/"
description: "icetime – generate timing estimates"
---

<p><b></b> <b></b><b>icetime </b><b>- generate timing estimates</b> <b></b><b></b> <br/> <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>  icetime [OPTIONS] FILE.asc</code></pre><h2>DESCRIPTION</h2>
<p>Generate timing estimates from a textual bitstream file (such as output from arachne-pnr).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-p</b> &lt;pcf_file&gt;</b></dt> 
<dd>Specify PCF file to use (needed for correct IO pin names).</dd> 
<dt><b><b>-P</b> &lt;chip_package&gt;</b></dt> 
<dd>Specify chip package (needed for correct IO pin names).</dd> 
<dt><b><b>-g</b> &lt;net_index&gt;</b></dt> 
<dd>Write a graphviz description of the interconnect tree that includes the given net to 'icetime_graph.dot'.</dd> 
<dt><b><b>-o</b> &lt;output_file&gt;</b></dt> 
<dd>Write verilog netlist to the named file. Use '-' for stdout.</dd> 
<dt><b><b>-r</b> &lt;output_file&gt;</b></dt> 
<dd>Write timing report to the named file (instead of stdout).</dd> 
<dt><b><b>-d</b> lp1k|hx1k|lp8k|hx8k</b></dt> 
<dd>Select the device type (default = lp variant).</dd> 
<dt><b><b>-m</b></b></dt> 
<dd>Enable max_span_hack for conservative timing estimates.</dd> 
<dt><b><b>-i</b></b></dt> 
<dd>Only consider interior timing paths (not to/from IOs).</dd> 
<dt><b><b>-t</b></b></dt> 
<dd>Print a timing estimate (based on topological timing analysis).</dd> 
<dt><b><b>-T</b> &lt;net_name&gt;</b></dt> 
<dd>Print a timing estimate for the specified net.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Verbose mode (print all interconnect trees).</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Sebastian Kuzminsky &lt;seb@highlab.com&gt; for the Debian project (and may be used by others).</p>
