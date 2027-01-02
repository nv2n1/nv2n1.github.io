---
title: "convertECL(1)"
name: "convertecl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convertecl/"
description: "convertECL – Converter for Eclipse files (binary <-> formatted format)"
---

<p>convertECL – Converter for Eclipse files (binary &lt;-&gt; formatted format)</p> <h2>SYNOPSIS</h2>
<pre><code>convertECL [OPTIONS] ECL_DECK_FILENAME</code></pre><h2>DESCRIPTION</h2>
<p>convertECL needs one argument which is the input file to be converted. If this is a binary file the output file will be formatted. If the input file is formatted the output will be binary.</p>
<p>In addition, the program takes these options (which must be given before the arguments):</p> <h2>OPTIONS</h2>
<p><b>-h</b> Print help and exit.</p>
<dl> 
<dt><b>-l</b> list report step numbers in the selected restart file.</dt> 
 
<dt><b>-g</b> Convert file to grdecl format.</dt> 
 
<dt><b>-o</b> <i>OUTPUT_FILENAME</i> Specify output file name (only valid with grdecl option).</dt> 
 
<dt><b>-i</b> Enforce IX standard on output file.</dt> 
 
<dt><b>-r</b> extract and convert a specific report time step number from a unified restart file.</dt> 

</dl>
