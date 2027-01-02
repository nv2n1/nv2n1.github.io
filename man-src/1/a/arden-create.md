---
title: "arden-create(1)"
name: "arden-create"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arden-create/"
description: "arden-create – generate an artificial reference genome (AR) from a given input"
---

<p>arden-create – generate an artificial reference genome (AR) from a given input</p> <h2>SYNOPSIS</h2>
<pre><code>arden-create [options] [OUTPUTFOLDER] [INPUT FASTA]...</code></pre><h2>DESCRIPTION</h2>
<p>Script to generate an artificial reference genome (AR) from a given input. The AR fulfills the following conditions by default settings:</p>
<dl> 
<dt>1</dt> 
<dd>has a nucleotide distribution equal to the input genome</dd> 
<dt>2</dt> 
<dd>has an amino acid (aa) distribution equal to the input genome</dd> 
<dt>3</dt> 
<dd>keeps the aa neighborhood similar to the neighborhood in input genome</dd> 
<dt>4</dt> 
<dd>protects start and stop codons from mutations</dd>
</dl> <h2>OPTIONS</h2>
<p>Required Arguments:</p>
<dl> 
<dt><i>OUTPUTFOLDER</i></dt> 
<dd>complete path to output destination folder</dd> 
<dt><i>INPUT FASTA</i></dt> 
<dd>Single sequence Fasta file.</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-d</b> DISTANCE, <b>--distance</b>=<i>DISTANCE</i></dt> 
<dd>distance between 2 mutations on DNA level. The minimum distance will then be d-3. [default: 15]</dd> 
<dt><b>-o</b> ORF, <b>--orf</b>=<i>ORF</i></dt> 
<dd>1- protect ORF structure from mutations. 0 - allow mutations in start / stop codon [default: 1]</dd> 
<dt><b>-r</b> REVSUB, <b>--revsub</b>=<i>REVSUB</i></dt> 
<dd>1 - reverse substitution if no suitable counterpart was found (balanced mutation). 0 - keep the unbalanced mutations.[default: 1]</dd> 
<dt><b>-m</b> RANDOM, <b>--random</b>=<i>RANDOM</i></dt> 
<dd>1/0 variable. 1 - shuffled starting positions for the</dd>
<dd>mutations. 0 - linear mutation [default: 1]</dd></dl>
<dl> 
<dt><b>-s</b> SORF, <b>--saveorfs</b>=<i>SORF</i></dt> 
<dd>Save found start and stop codons in a pickle file (can be loaded if the input fasta is used again if a filename is specified). [default: ]</dd> 
<dt><b>-l</b> LORF, <b>--loadorfs</b>=<i>LORF</i></dt> 
<dd>Specify filename to a previously created pickle file (contains positions of start/stop codons) [default: ]</dd> 
<dt><b>-n</b> NAME, <b>--name</b>=<i>NAME</i></dt> 
<dd>Specify name which will be used as header. [default: ]</dd> 
<dt><b>-p</b> PEXAMPLES, <b>--pexamples</b>=<i>PEXAMPLES</i></dt> 
<dd>set to 1 if you want to print examples</dd>
</dl>
