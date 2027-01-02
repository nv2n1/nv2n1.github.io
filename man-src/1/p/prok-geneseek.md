---
title: "prok-geneseek(1)"
name: "prok-geneseek"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prok-geneseek/"
description: "prok-geneseek – <optional description of the program>"
---

<p>prok-geneseek – &lt;optional description of the program&gt;</p> <h2>SYNOPSIS</h2>
<pre><code>prok-geneseek [options] &lt;database&gt; &lt;sequences ...&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-S</b> START, <b>--start</b>=<i>START</i></dt> 
<dd>define a start codon [default: <b>-S</b> ATG]</dd> 
<dt><b>-E</b> STOP, <b>--stop</b>=<i>STOP</i></dt> 
<dd>define a stop codon [default: <b>-E</b> TAG <b>-E</b> TAA <b>-E</b> TGA]</dd> 
<dt><b>-j</b> THREADS, <b>--threads</b>=<i>THREADS</i></dt> 
<dd>number of threads [default: 16]</dd> 
<dt><b>-p</b> PROCESSES, <b>--processes</b>=<i>PROCESSES</i></dt> 
<dd>number of parallel processes to run [default: 2]</dd> 
<dt><b>-e</b> EVALUE, <b>--evalue</b>=<i>EVALUE</i></dt> 
<dd>maximum e-value [default: 1e-30]</dd> 
<dt><b>-I</b> IDENTITY, <b>--identity</b>=<i>IDENTITY</i></dt> 
<dd>minimum percent identity [default: 0.45]</dd> 
<dt><b>-L</b> FRACTION, <b>--length</b>=<i>FRACTION</i></dt> 
<dd>allowable relative error in hit length [default: 0.2]</dd> 
<dt><b>-O</b> bases, <b>--orflen</b>=<i>bases</i></dt> 
<dd>minimum allowable length for ORFs [default: 300]</dd> 
<dt><b>-d</b> DIRECTORY, <b>--directory</b>=<i>DIRECTORY</i></dt> 
<dd>set working directory [default: current]</dd> 
<dt><b>-P</b> PLOTTER, <b>--plotter</b>=<i>PLOTTER</i></dt> 
<dd>plotting module [default: biotools.analysis.plot]</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print debug messages [default: False]</dd> 
<dt><b>--no-plots</b></dt> 
<dd>suppress the drawing of plots [default: False]</dd> 
<dt><b>--no-predict</b></dt> 
<dd>don't predict genes, instead treat the input files as predicted genes [default: False]</dd> 
<dt><b>--no-cluster</b></dt> 
<dd>don't cluster the sequences, instead treat the input files as alignments [default: False]</dd> 
<dt><b>--no-rename</b></dt> 
<dd>don't rename the fasta and clustal files [default: False]</dd> 
<dt><b>--no-reports</b></dt> 
<dd>don't generate files for variance data [default: False]</dd> 
<dt><b>--no-calculation</b></dt> 
<dd>don't calculate sequence variance [default: False]</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
