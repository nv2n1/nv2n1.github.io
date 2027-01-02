---
title: "tabulate(1)"
name: "tabulate"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tabulate/"
description: "tabulate – Pretty-print tabulate data."
---

<p>tabulate – Pretty-print tabulate data.</p> <h2>SYNOPSIS</h2>
<pre><code>tabulate [options] [FILE ...]</code></pre><h2>DESCRIPTION</h2>
<p>See also &lt;https://github.com/astanin/python-tabulate&gt;.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this message.</dd> 
<dt><b>-1</b>, <b>--header</b></dt> 
<dd>use the first row of data as a table header</dd> 
<dt><b>-o</b> FILE, <b>--output</b> FILE</dt> 
<dd>print table to FILE (default: stdout)</dd> 
<dt><b>-s</b> REGEX, <b>--sep</b> REGEX</dt> 
<dd>use a custom column separator (default: whitespace)</dd> 
<dt><b>-F</b> FPFMT, <b>--float</b> FPFMT</dt> 
<dd>floating point number format (default: g)</dd> 
<dt><b>-f</b> FMT, <b>--format</b> FMT</dt> 
<dd>set output table format; supported formats: plain, simple, grid, fancy_grid, pipe, orgtbl, rst, mediawiki, html, latex, latex_booktabs, tsv (default: simple)  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by ChangZhuo Chen &lt;czchen@gmail.com&gt; for the <b>Debian GNU/Linux</b> system (but may be used by others).</p>
