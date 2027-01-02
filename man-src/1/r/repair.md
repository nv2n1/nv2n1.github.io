---
title: "repair(1)"
name: "repair"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repair/"
description: "repair – toolkit for processing next-gen sequencing data"
---

<p>repair – toolkit for processing next-gen sequencing data</p> <h2>DESCRIPTION</h2>
<p>repair Version 2.0.4</p>
<dl> 
 
<dd>Find reads that are from the same pair in the input and then place them next</dd>
</dl>
<p>to each other in the output. A dummy read is added for each singleton read that does not have a pair. The output file is compatible with featureCounts program.</p>
<p>Usage:</p>
<dl> 
 
<dd>./repair [options] <b>-i</b> &lt;input_file&gt; <b>-o</b> &lt;output_file&gt;</dd>
</dl>
<p>Required arguments:</p>
<dl> 
<dt><b>-i</b> &lt;string&gt;</dt> 
<dd>Name of input file. BAM format by default.</dd> 
<dt><b>-o</b> &lt;string&gt;</dt> 
<dd>Name of output file. The output file is in BAM format.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-S</b></dt> 
<dd>The input file is in SAM format.</dd> 
<dt><b>-c</b></dt> 
<dd>Compress the output BAM file. This will reduce the size of BAM file, but will increase the time of retrieving reads from BAM file.</dd> 
<dt><b>-T</b> &lt;int&gt;</dt> 
<dd>Number of CPU threads. 8 by default.</dd> 
<dt><b>-d</b></dt> 
<dd>Do not add dummy reads for singleton reads.</dd> 
<dt><b>-t</b></dt> 
<dd>Do not include sequences and quality scores of reads in the output file.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Alexandre Mestiashvili for the Debian distribution and <br/> can be used for any other usage of the program.</p>
