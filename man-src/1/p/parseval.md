---
title: "parseval(1)"
name: "parseval"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parseval/"
description: "parseval – comparative analysis of two alternative sources of annotation"
---

<p>parseval – comparative analysis of two alternative sources of annotation</p> <h2>SYNOPSIS</h2>
<pre><code>parseval [options] reference.gff3 prediction.gff3</code></pre><h2>DESCRIPTION</h2>
<p>Basic options:</p>
<dl> 
<dt><b>-d</b>|--debug:</dt> 
<dd>Print debugging messages</dd> 
<dt><b>-h</b>|--help:</dt> 
<dd>Print help message and exit</dd> 
<dt><b>-l</b>|--delta: INT</dt> 
<dd>Extend gene loci by this many nucleotides; default is 0</dd> 
<dt><b>-V</b>|--verbose:</dt> 
<dd>Print verbose warning messages</dd> 
<dt><b>-v</b>|--version:</dt> 
<dd>Print version number and exit</dd>
<dd>Output options:</dd></dl>
<dl> 
<dt><b>-a</b>|--datashare: STRING</dt> 
<dd>Location from which to copy shared data for HTML output (if `make install' has not yet been run)</dd> 
<dt><b>-f</b>|--outformat: STRING</dt> 
<dd>Indicate desired output format; possible options: 'csv', 'text', or 'html' (default='text'); in 'text' or 'csv' mode, will create a single file; in 'html' mode, will create a directory</dd> 
<dt><b>-g</b>|--nogff3:</dt> 
<dd>Do no print GFF3 output corresponding to each comparison</dd> 
<dt><b>-o</b>|--outfile: FILENAME</dt> 
<dd>File/directory to which output will be written; default is the terminal (STDOUT)</dd> 
<dt><b>-p</b>|--nopng:</dt> 
<dd>In HTML output mode, skip generation of PNG graphics for each gene locus</dd> 
<dt><b>-s</b>|--summary:</dt> 
<dd>Only print summary statistics, do not print individual comparisons</dd> 
<dt><b>-w</b>|--overwrite:</dt> 
<dd>Force overwrite of any existing output files</dd> 
<dt><b>-x</b>|--refrlabel: STRING</dt> 
<dd>Optional label for reference annotations</dd> 
<dt><b>-y</b>|--predlabel: STRING</dt> 
<dd>Optional label for prediction annotations</dd>
<dd>Filtering options:</dd></dl>
<dl> 
<dt><b>-k</b>|--makefilter</dt> 
<dd>Create a default configuration file for filtering reported results and quit, performing no comparisons</dd> 
<dt><b>-r</b>|--filterfile: STRING</dt> 
<dd>Use the indicated configuration file to filter reported results;</dd> 
<dt><b>-t</b>|--maxtrans: INT</dt> 
<dd>Maximum transcripts allowed per locus; use 0 to disable limit; default is 32</dd>
</dl>
