---
title: "jpi-analyzer(1)"
name: "jpi-analyzer"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jpi-analyzer/"
description: "jpia – Parse a JPI EDM file and export flights to CSV"
---

<p>jpia – Parse a JPI EDM file and export flights to CSV</p> <h2>SYNOPSIS</h2>
<p>jpia [OPTIONS] COMMAND [ARGS]</p><p>jpi-analyzer [OPTIONS] COMMAND [ARGS]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>jpia</b> command.</p>
<p><b>jpia</b> displays and converts information from JP Instruments .jpi data files</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--file</b> <i>FILE</i></dt> 
<dd>Path to a .jpi file [required]</dd> 
<dt><b>--help</b></dt> 
<dd>Show help message</dd>
</dl> <h2>COMMANDS</h2>
<pre><b>csv</b>     Export flights to CSV (one file per flight)
<b>info</b>    Print file metadata and one-line summary per flight</pre> <h2>ARGUMENTS</h2> <h3>csv</h3>
<dl> 
<dt><b>-F</b>, <b>--flights</b> <i>TEXT</i></dt> 
<dd>Flights to include: 'all' or comma-separated list of IDs or indices, omit for interactive picker.</dd> 
<dt><b>-m</b>, <b>--metrics</b> <i>TEXT</i></dt> 
<dd>Metric codes: 'all' or comma-separated list (e.g. 'E1,C1,MAP,RPM')</dd> 
<dt><b>-o</b>, <b>--out-dir</b> <i>DIRECTORY</i></dt> 
<dd>Directory to write CSVs to  </dd>
</dl> <h2>AUTHOR</h2>
<p>jpi-analyzer was written by Sophie Bertsch &lt;git@sophie.bertsch.de&gt;.</p>
<p>This manual page was written by Jakob Haufe &lt;sur5r@debian.org&gt;, for the Debian project (and may be used by others).</p>
