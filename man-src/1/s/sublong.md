---
title: "sublong(1)"
name: "sublong"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sublong/"
description: "sublong – toolkit for processing next-gen sequencing data"
---

<p>sublong – toolkit for processing next-gen sequencing data</p> <h2>DESCRIPTION</h2>
<p>Please specify the input, output files and the index.</p>
<p>Sublong v2.0.4</p>
<p>Usage:</p>
<p>./sublong [options] <b>-i</b> &lt;index_name&gt; <b>-r</b> &lt;input&gt; <b>-o</b> &lt;output&gt;</p>
<p>## Mandatory arguments:</p>
<dl> 
<dt><b>-i</b> &lt;string&gt;</dt> 
<dd>Base name of the index. The index must be built as a full index and has only one block.</dd> 
<dt><b>-r</b> &lt;string&gt;</dt> 
<dd>Name of an input read file. Acceptable formats include gzipped FASTQ and FASTQ (automatically identified).</dd> 
<dt><b>-o</b> &lt;string&gt;</dt> 
<dd>Name of an output file in BAM format.</dd>
</dl>
<p>## Optional arguments: # input reads and output</p>
<dl> 
<dt><b>--SAMoutput</b></dt> 
<dd>Save mapping results in SAM format.</dd>
</dl>
<p># number of CPU threads</p>
<dl> 
<dt><b>-T</b> &lt;int&gt;</dt> 
<dd>Number of CPU threads used. 1 by default.</dd>
</dl>
<p># others</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Output version of the program.</dd> 
<dt><b>-X</b></dt> 
<dd>Turn on the RNA-seq mode.</dd>
</dl>
<p>Refer to Users Manual for detailed description to the arguments.</p> <h2>AUTHOR</h2><p> This manpage was written by Alexandre Mestiashvili for the Debian distribution and <br/> can be used for any other usage of the program.</p>
