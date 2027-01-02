---
title: "fastaq-to_random_subset(1)"
name: "fastaq-to_random_subset"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-to_random_subset/"
description: "fastaq_to_random_subset – Make a random sample of sequences (and optionally mates as well)"
---

<p>fastaq_to_random_subset – Make a random sample of sequences (and optionally mates as well)</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_to_random_subset [options] &lt;infile&gt; &lt;outfile&gt; &lt;percent&gt;</p>
<p>Takes a random subset of reads from a sequence file and optionally the corresponding read from a mates file. Output is interleaved if mates file given</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of input file</dd> 
<dt>outfile</dt> 
<dd>Name of output file</dd> 
<dt>FLOAT</dt> 
<dd>Per cent probability of keeping any given read (pair) in [0,100]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--mate_file</b> MATE_FILE</dt> 
<dd>Name of mates file</dd> 
<dt><b>--seed</b> INT</dt> 
<dd>Seed for random number generator. If not given, python's default is used</dd>
</dl>
