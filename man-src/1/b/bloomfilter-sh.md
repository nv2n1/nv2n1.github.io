---
title: "bloomfilter.sh(1)"
name: "bloomfilter-sh"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bloomfilter-sh/"
description: "bloomfilter.sh – Filters reads potentially sharing a kmer with a reference"
---

<p>bloomfilter.sh – Filters reads potentially sharing a kmer with a reference</p> <h2>SYNOPSIS</h2>
<pre><code>bloomfilter.sh in=&lt;input file&gt; out=&lt;nonmatches&gt; outm=&lt;matches&gt; ref=&lt;reference&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Filters reads potentially sharing a kmer with a reference. The more memory, the higher the accuracy. Reads going to outu are guaranteed to not match the reference, but reads going to outm might may or may not match the reference.</p> <h2>EXAMPLES</h2>
<p>bloomfilter.sh in=reads.fq outm=nonhuman.fq outm=human.fq k=31 minhits=3 ref=human.fa</p>
<p>Error correction and depth filtering can be done simultaneously.</p> <h2>OPTIONS</h2> <h3>File parameters:</h3>
<dl> 
<dt>in=&lt;file&gt;</dt> 
<dd>Primary input, or read 1 input.</dd> 
<dt>in2=&lt;file&gt;</dt> 
<dd>Read 2 input if reads are in two files.</dd> 
<dt>outm=&lt;file&gt;</dt> 
<dd>(out) Primary matched read output.</dd> 
<dt>outm2=&lt;file&gt;</dt> 
<dd>(out2) Matched read 2 output if reads are in two files.</dd> 
<dt>outu=&lt;file&gt;</dt> 
<dd>Primary unmatched read output.</dd> 
<dt>outu2=&lt;file&gt;</dt> 
<dd>Unmatched read 2 output if reads are in two files.</dd> 
<dt>ref=&lt;file&gt;</dt> 
<dd>Reference sequence file, or a comma-delimited list.</dd>
<dd>For depth-based filtering, set this to the same as the input.</dd></dl>
<dl> 
<dt>overwrite=t</dt> 
<dd>(ow) Set to false to force the program to abort rather than overwrite an existing file.</dd>
</dl> <h3>Hashing parameters:</h3>
<dl> 
<dt>k=31</dt> 
<dd>Kmer length.</dd> 
<dt>hashes=2</dt> 
<dd>Number of hashes per kmer. Higher generally reduces false positives at the expense of speed.</dd> 
<dt>minprob=0.5</dt> 
<dd>Ignore reference kmers with probability of being correct below this (affects fastq references only).</dd> 
<dt>memmult=1.0</dt> 
<dd>Fraction of free memory to use for Bloom filter. 1.0 should generally work; if the program crashes with an out of memory error, set this lower. Higher increases specificity.</dd> 
<dt>cells=</dt> 
<dd>Option to set the number of cells manually. By default this will be autoset to use all available memory. The only reason to set this is to ensure deterministic output.</dd> 
<dt>seed=0</dt> 
<dd>This will change the hash function used.</dd>
</dl> <h3>Reference-matching parameters:</h3>
<dl> 
<dt>minhits=3</dt> 
<dd>Consecutive kmer hits for a read to be considered matched.</dd>
<dd>Higher reduces false positives at the expense of sensitivity.</dd></dl>
<dl> 
<dt>mincount=1</dt> 
<dd>Minimum number of times a read kmer must occur in the reference to be considered a match.</dd> 
<dt>requireboth=f</dt> 
<dd>Require both reads in a pair to match the ref in order to go to outm.</dd>
<dd>By default, pairs go to outm if either matches.</dd></dl> <h3>Java Parameters</h3>
<dl> 
<dt><b>-Xmx</b></dt> 
<dd>This will set Java's memory usage, overriding autodetection.</dd>
<dd><b>-Xmx20g</b> will specify 20 gigs of RAM, and <b>-Xmx200m</b> will specify 200 megs. The max is typically 85% of physical memory.</dd></dl>
<dl> 
<dt><b>-eoom</b></dt> 
<dd>This flag will cause the process to exit if an out-of-memory exception occurs. Requires Java 8u92+.</dd> 
<dt><b>-da</b></dt> 
<dd>Disable assertions.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Brian Bushnell</p>
<p>Please contact Brian Bushnell at bbushnell@lbl.gov if you encounter any problems.</p>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
