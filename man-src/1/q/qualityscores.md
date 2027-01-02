---
title: "qualityScores(1)"
name: "qualityscores"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qualityscores/"
description: "qualityScores – toolkit for processing next-gen sequencing data"
---

<p>qualityScores – toolkit for processing next-gen sequencing data</p> <h2>DESCRIPTION</h2>
<p>qualityScore Version 2.0.4</p>
<dl> 
 
<dd>Retrieve Phred score for read bases</dd>
</dl>
<p>Usage:</p>
<dl> 
 
<dd>./qualityScores [options] <b>-i</b> &lt;input_file&gt; <b>-o</b> &lt;output_file&gt;</dd>
</dl>
<p>Required arguments:</p>
<dl> 
<dt><b>-i</b> &lt;string&gt;</dt> 
<dd>Name of input file including read data. The default format is Fastq.</dd> 
<dt><b>-o</b> &lt;string&gt;</dt> 
<dd>Name of output file that is a text file including Phred scores for each read base.</dd>
</dl>
<p>Optional arguments:</p>
<p><b>--gzFASTQinput</b> Input file is in gzipped Fastq format.</p>
<dl> 
<dt><b>--BAMinput</b></dt> 
<dd>Input file is in BAM format.</dd> 
<dt><b>--SAMinput</b></dt> 
<dd>Input file is in SAM format.</dd> 
<dt><b>--first-end</b></dt> 
<dd>Use only first reads in paired-end data. Only applicable for paired-end BAM/SAM input.</dd> 
<dt><b>--second-end</b></dt> 
<dd>Use only second reads in paired-end data. Only applicable for paired-end BAM/SAM input.</dd>
</dl>
<p><b>--counted-reads</b> &lt;int&gt; Total number of reads to be extracted from the input</p>
<dl> 
 
<dd>file. 10,000 by default.</dd>
</dl>
<p><b>--phred-offset</b> &lt;33|64&gt; refer to subread aligner.</p> <h2>AUTHOR</h2><p> This manpage was written by Alexandre Mestiashvili for the Debian distribution and <br/> can be used for any other usage of the program.</p>
