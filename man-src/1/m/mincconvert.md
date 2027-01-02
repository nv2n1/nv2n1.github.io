---
title: "mincconvert(1)"
name: "mincconvert"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincconvert/"
description: "mincconvert – convert between MINC 1 to MINC 2 format."
---

<p>mincconvert – convert between MINC 1 to MINC 2 format.</p> <h2>SYNOPSIS</h2>
<p>mincconvert [-clobber] [-2] infile outfile</p><p>mincconvert -help</p><h2>DESCRIPTION</h2>
<p><i>mincconvert</i> copies the input file to the output file, possibly converting the file from MINC 1 to MINC 2 format, or vice versa.</p>
<p>With the <b>-template</b> flag, <i>mincconvert</i> creates a &quot;template&quot; volume from the input MINC volume. The template volume preserves all of the structure (dimensions, variables, and attributes) of the input MINC volume but omits all data. Any attempt to read data will return zeroes.</p>
<p>The resulting file is typically much shorter than a normal MINC volume, and may be useful for scripts which want to carry such structural information forward into their output files. As a hint to future programmers and users, this program places a special global attribute in the file, with the name <b>class</b> and the value <b>template</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-2</b></dt> 
<dd>Create a MINC 2 format file</dd> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite a pre-existing output file. <b>-help</b> Print a summary of command line options and exit</dd> 
<dt><b>-template</b></dt> 
<dd>Create a template file.</dd> 
<dt><b>-compress</b> <i>N</i></dt> 
<dd>Compress file with compression level <i>N</i>. Valid compression levels are 0 for no compression to 9 for maximum compression. The option has no effect if the output file is a MINC 1 file.</dd> 
<dt><b>-chunk</b> <i>M</i></dt> 
<dd>Store file in a block-structured arrangement, using hypercubes of edge length <i>M</i>. The option has no effect if the output file is a MINC 1 file.</dd> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Bert Vincent - bert@bic.mni.mcgill.ca</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 2003 by Robert Vincent and the Montreal Neurological Institute.</p>
