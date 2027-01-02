---
title: "nc4tonc3(1)"
name: "nc4tonc3"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nc4tonc3/"
description: "nc4tonc3 – a program to convert a classic netCDF 4 file to netCDF 3 format"
---

<p>nc4tonc3 – a program to convert a classic netCDF 4 file to netCDF 3 format</p> <h2>SYNOPSIS</h2>
<pre><code>nc4tonc3 [-h] [-o] [--chunk] netcdf4filename netcdf3filename</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>nc4tonc3</b> command.</p>
<p><b>nc4tonc3</b> is a program that converts a netCDF 4 file (in NETCDF4_CLASSIC format) to netCDF 3 format.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Shows a summary of the available options.</dd> 
<dt><b>-o</b></dt> 
<dd>Overwrite destination file (default is to raise an error if output file already exists).</dd> 
<dt><b>--quiet=(0|1)</b></dt> 
<dd>If set to 1, don't print any diagnostic information.</dd> 
<dt><b>--format</b></dt> 
<dd>Choose the netcdf3 format to use. NETCDF3_64BIT is used by default, or it can be set to NETCDF3_CLASSIC.</dd> 
<dt><b>--chunk=(integer)</b></dt> 
<dd>The number of records along unlimited dimension to write at once. The default is 10. It is ignored if there is no unlimited dimension. If chunk=0, this means write all the data at once.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ncinfo</b>(1), <b>nc3tonc4</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ross Gammon &lt;rossgammon@mail.dk&gt; based on the options displayed by nc3tonc4 -h.</p>
