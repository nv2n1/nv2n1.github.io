---
title: "bedops(1)"
name: "bedops"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bedops/"
description: "bedops – manual page for bedops 2.4.42+dfsg"
---

<p>bedops – manual page for bedops 2.4.42+dfsg</p> <h2>DESCRIPTION</h2>
<p>bedops</p>
<dl> 
 
<dd>citation: http://bioinformatics.oxfordjournals.org/content/28/14/1919.abstract</dd> 
 
<dd>https://doi.org/10.1093/bioinformatics/bts277</dd>
</dl>
<dl> 
<dt>version:</dt> 
<dd>2.4.42 (typical)</dd> 
<dt>authors:</dt> 
<dd>Shane Neph &amp; Scott Kuehn</dd>
<dd>USAGE: bedops [process-flags] &lt;operation&gt; &lt;File(s)&gt;*</dd> 
 
<dd>Every input file must be sorted per the sort-bed utility. Each operation requires a minimum number of files as shown below.</dd> 
 
<dd>There is no fixed maximum number of files that may be used.</dd> 
 
<dd>Input files must have at least the first 3 columns of the BED specification. The program accepts BED and Starch file formats. May use '-' for a file to indicate reading from standard input (BED format only).</dd> 
 
<dd>Process Flags:</dd></dl>
<p><b>--chrom</b> &lt;chromosome&gt; Jump to and process data for given &lt;chromosome&gt; only.</p>
<dl> 
<dt><b>--ec</b></dt> 
<dd>Error check input files (slower).</dd> 
<dt><b>--header</b></dt> 
<dd>Accept headers (VCF, GFF, SAM, BED, WIG) in any input file.</dd> 
<dt><b>--help</b></dt> 
<dd>Print this message and exit successfully.</dd> 
<dt><b>--help-</b>&lt;operation&gt;</dt> 
<dd>Detailed help on &lt;operation&gt;. An example is <b>--help-c</b> or <b>--help-complement</b></dd> 
<dt><b>--range</b> L:R</dt> 
<dd>Add 'L' bp to all start coordinates and 'R' bp to end coordinates. Either value may be + or - to grow or shrink regions. With the <b>-e</b>/-n operations, the first (reference) file is not padded, unlike all other files.</dd> 
<dt><b>--range</b> S</dt> 
<dd>Pad or shrink input file(s) coordinates symmetrically by S. This is shorthand for: <b>--range</b> <b>-S</b>:S.</dd> 
<dt><b>--version</b></dt> 
<dd>Print program information.</dd>
<dd>Operations: (choose one of)</dd></dl>
<p><b>-c</b>, <b>--complement</b> [-L] File1 [File]*</p>
<p><b>-d</b>, <b>--difference</b> ReferenceFile File2 [File]*</p>
<p><b>-e</b>, <b>--element-of</b> [bp | percentage] ReferenceFile File2 [File]*</p>
<dl> 
<dt>by default, <b>-e</b> 100% is used.</dt> 
<dd>'bedops <b>-e</b> 1' is also popular.</dd>
</dl>
<p><b>-i</b>, <b>--intersect</b> File1 File2 [File]*</p>
<p><b>-m</b>, <b>--merge</b> File1 [File]*</p>
<p><b>-n</b>, <b>--not-element-of</b> [bp | percentage] ReferenceFile File2 [File]*</p>
<dl> 
<dt>by default, <b>-n</b> 100% is used.</dt> 
<dd>'bedops <b>-n</b> 1' is also popular.</dd>
</dl>
<p><b>-p</b>, <b>--partition</b> File1 [File]*</p>
<p><b>-s</b>, <b>--symmdiff</b> File1 File2 [File]*</p>
<p><b>-u</b>, <b>--everything</b> File1 [File]*</p>
<p><b>-w</b>, <b>--chop</b> [bp] [--stagger &lt;nt&gt;] [-x] File1 [File]*</p>
<dl> 
 
<dd>by default, <b>-w</b> 1 is used with no staggering.</dd>
</dl>
<p>Example: bedops <b>--range</b> 10 <b>-u</b> file1.bed</p>
<dl> 
 
<dd>NOTE: Only operations <b>-e</b>|n|u preserve all columns (no flattening)</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>bedops</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>bedops</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info bedops</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
