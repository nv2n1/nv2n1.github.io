---
title: "bp_hmmer_to_table.pl(1)"
name: "bp_hmmer_to_table-pl"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_hmmer_to_table-pl/"
description: "bp_hmmer_to_table – turn HMMER output into tabular format"
---

<p>bp_hmmer_to_table – turn HMMER output into tabular format</p> <h2>SYNOPSIS</h2>
<pre><code> bp_hmmer_to_table [-e evaluefilter] [-b bitscorefilter] [--header] [-o outfile] inputfile1 inputfile2 ...</code></pre><h2>DESCRIPTION</h2>
<p>Command line options: <br/> -e/--evalue evalue -- filter by evalue <br/> -b/--bitscore bitscore -- filter by bitscore <br/> --header -- boolean flag to print column header <br/> -o/--out -- optional outputfile to write data, <br/> otherwise will write to STDOUT <br/> -h/--help -- show this documentation</p>
<p>Not technically a SearchIO script as this doesn't use any Bioperl components but is a useful and fast. The output is tabular output.</p>

<pre>  query sequence/domain (these are flip-flopped for hmmsearch / hmmpfam)  
  query start
  query end
  domain/sequence name or PFAM accession 
  hit start
  hit end
  score
  e-value
  domain/sequence name (these are flip-flopped for hmmsearch / hmmpfam)
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Jason Stajich jason_at_bioperl-dot-org</p>
