---
title: "parse-examl(1)"
name: "parse-examl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parse-examl/"
description: "parse-examl – transform an alignment file in relaxed phylip format into a binary file format that can be read by ExaML"
---

<p>parse-examl – transform an alignment file in relaxed phylip format into a binary file format that can be read by ExaML</p> <h2>SYNOPSIS</h2>
<pre><code>parse-examl -s sequenceFileName -n outputFileName -m substitutionModel [-c] [-q] [-h]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b> Model of</dt> 
<dd>Nucleotide or Amino Acid Substitution:</dd>
<dd>For Binary data use: BIN For DNA data use: DNA For AA data use: PROT</dd></dl>
<dl> 
<dt><b>-c</b></dt> 
<dd>disable site pattern compression</dd> 
<dt><b>-q</b></dt> 
<dd>Specify the file name which contains the assignment of models to alignment partitions for multiple models of substitution. For the syntax of this file please consult the manual.</dd> 
<dt><b>-h</b></dt> 
<dd>Display this help message.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
