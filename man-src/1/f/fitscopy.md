---
title: "fitscopy(1)"
name: "fitscopy"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fitscopy/"
description: "fitscopy – copy FITS files with optional filtering"
---

<p>fitscopy – copy FITS files with optional filtering</p> <h2>SYNOPSIS</h2>
<pre><code>fitscopy inputfile outputfile</code></pre><h2>DESCRIPTION</h2>
<p>Copy an input file to an output file, optionally filtering the file in the process. This seemingly simple program can apply powerful filters which transform the input file as it is being copied. Filters may be used to extract a subimage from a larger image, select rows from a table, filter a table with a GTI time extension or a SAO region file, create or delete columns in a table, create an image by binning (histogramming) 2 table columns, and convert IRAF format *.imh or raw binary data files into FITS images.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>simple file copy</dt> 
<dd><b>fitscopy in.fit out.fit</b></dd> 
<dt>stdin to stdout</dt> 
<dd><b>fitscopy - -</b></dd> 
<dt>copy a subimage</dt> 
<dd><b>fitscopy in.fit[11:50,21:60] out.fit</b></dd> 
<dt>IRAF image to FITS</dt> 
<dd><b>fitscopy iniraf.imh out.fit</b></dd> 
<dt>raw array to FITS</dt> 
<dd><b>fitscopy in.dat[i512,512] out.fit</b></dd> 
<dt>copy rows with pi&gt;35</dt> 
<dd><b>fitscopy in.fit[events][pi&gt;35] out.fit</b></dd> 
<dt>bin an image</dt> 
<dd><b>fitscopy in.fit[events][bin X,Y] out.fit</b></dd> 
<dt>new x column</dt> 
<dd><b>fitscopy in.fit[events][col x=.9*y] out.fit</b></dd> 
<dt>time filter</dt> 
<dd><b>fitscopy in.fit[events][gtifilter()] out.fit</b></dd> 
<dt>spatial filter</dt> 
<dd><b>fitscopy in.fit[2][regfilter(&quot;pow.reg&quot;)] out.fit</b></dd>
</dl>
<p>Note that it may be necessary to enclose the input file name in single quote characters on the Unix command line.</p> <h2>SEE ALSO</h2>
<p><b>fpack</b>(1), <b>funpack</b>(1).</p>
