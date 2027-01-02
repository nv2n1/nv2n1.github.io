---
title: "bp_fastam9_to_table(1)"
name: "bp_fastam9_to_table"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_fastam9_to_table/"
description: "fastm9_to_table – turn FASTA -m 9 output into NCBI -m 9 tabular output"
---

<p>fastm9_to_table – turn FASTA -m 9 output into NCBI -m 9 tabular output</p> <h2>SYNOPSIS</h2>
<pre><code> fastm9_to_table [-e evaluefilter] [-b bitscorefilter] [--header] [-o outfile] inputfile1 inputfile2 ...</code></pre><h2>DESCRIPTION</h2>
<p>Command line options: <br/> -e/--evalue evalue -- filter by evalue <br/> -b/--bitscore bitscore -- filter by bitscore <br/> --header -- boolean flag to print column header <br/> -o/--out -- optional outputfile to write data, <br/> otherwise will write to STDOUT <br/> -h/--help -- show this documentation</p>
<p>Not technically a SearchIO script as this doesn't use any Bioperl components but is a useful and fast. The output is tabular output with the standard NCBI -m9 columns.</p>

<pre> queryname
 hit name
 percent identity
 alignment length
 number mismatches 
 number gaps
 query start  (if on rev-strand start &gt; end)
 query end 
 hit start (if on rev-strand start &gt; end)
 hit end 
 evalue
 bit score
</pre>
<p>Additionally 3 more columns are provided <br/> fasta score <br/> sw-score <br/> percent similar <br/> query length <br/> hit length <br/> query gaps <br/> hit gaps</p> <h2>AUTHOR - Jason Stajich</h2>
<p>Jason Stajich jason_at_bioperl-dot-org</p>
