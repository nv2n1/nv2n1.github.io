---
title: "nxconvert(1)"
name: "nxconvert"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nxconvert/"
description: "nxconvert – convert a NeXus file between different on disk file formats"
---

<p>nxconvert – convert a NeXus file between different on disk file formats</p> <h2>SYNOPSIS</h2>
<pre><code>nxconvert [-x|-h 4|-h 5|-d|-o keepws|-o table] [infile [outfile]]</code></pre><h2>DESCRIPTION</h2>
<p>NeXus supports different file formats for physical storage on disk or other media. <b>nxconvert</b> allows the user to convert a file to a different backend.</p>
<p>If no output file is supplied on the command line, the program asks for one interactively. Same if the input file is not given.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-x</b></dt> 
<dd>create XML output</dd> 
<dt><b>-h 4</b></dt> 
<dd>create HDF4 output</dd> 
<dt><b>-h 5</b></dt> 
<dd>create HDF5 output</dd> 
<dt><b>-d</b></dt> 
<dd>make a XML based definition file used for validating NeXus files (i.e. remove the data).</dd> 
<dt><b>-o keepws</b></dt> 
<dd>the XML file created should preserve whitespace.</dd> 
<dt><b>-o table</b></dt> 
<dd>the XML file created should write the data in a table format where the columns and rows are easily imported into spreadsheet programs.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>http://www.nexusformat.org</b></p> <h2>AUTHOR</h2>
<p>nxconvert was originally written by Freddie Akeroyd and Ray Osborn.</p>
<p>This manual page was written by Tobias Richter &lt;Tobias.Richter@diamond.ac.uk&gt; and may be used by others.</p>
