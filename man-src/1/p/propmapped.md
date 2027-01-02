---
title: "propmapped(1)"
name: "propmapped"
section: "1"
letter: "p"
url: "/docs/linux/man/1-propmapped/"
description: "propmapped – toolkit for processing next-gen sequencing data"
---

<p>propmapped – toolkit for processing next-gen sequencing data</p> <h2>DESCRIPTION</h2>
<p>propMapped v2.0.4</p>
<dl> 
 
<dd>Calculate the proportion of mapped reads/fragments.</dd>
</dl>
<p>Usage:</p>
<dl> 
 
<dd>./prommapped [options] <b>-i</b> &lt;file&gt;</dd>
</dl>
<p>Required arguments:</p>
<dl> 
<dt><b>-i</b> &lt;string&gt;</dt> 
<dd>An input file containing read mapping results. Both SAM or BAM formats are supported.</dd>
</dl>
<p>Optional arguments:</p>
<dl> 
<dt><b>-o</b> &lt;string&gt;</dt> 
<dd>Name of output file including mapping statistics.</dd> 
<dt><b>-f</b></dt> 
<dd>If specified, fragments (read pairs) will be counted instead of individual reads. This option is only applicable for paired-end reads.</dd> 
<dt><b>-p</b></dt> 
<dd>If specified, only properly paired reads will be counted. This option is only applicable for paired-end reads.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Alexandre Mestiashvili for the Debian distribution and <br/> can be used for any other usage of the program.</p>
