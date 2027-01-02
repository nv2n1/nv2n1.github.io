---
title: "fastaq-make_random_contigs(1)"
name: "fastaq-make_random_contigs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-make_random_contigs/"
description: "fastaq_make_random_contigs – Make contigs of random sequence"
---

<p>fastaq_make_random_contigs – Make contigs of random sequence</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_make_random_contigs [options] &lt;contigs&gt; &lt;length&gt; &lt;outfile&gt;</p>
<p>Makes a multi-FASTA file of random sequences, all of the same length. Each base has equal chance of being A,C,G or T</p> <h3>positional arguments:</h3>
<dl> 
<dt>contigs</dt> 
<dd>Number of contigs to make</dd> 
<dt>length</dt> 
<dd>Length of each contig</dd> 
<dt>outfile</dt> 
<dd>Name of output file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--first_number</b> FIRST_NUMBER</dt> 
<dd>If numbering the sequences, the first sequence gets this number [1]</dd> 
<dt><b>--name_by_letters</b></dt> 
<dd>Name the contigs A,B,C,... will start at A again if you get to Z</dd> 
<dt><b>--prefix</b> PREFIX</dt> 
<dd>Prefix to add to start of every sequence name</dd> 
<dt><b>--seed</b> SEED</dt> 
<dd>Seed for random number generator. Default is to use python's default</dd>
</dl>
