---
title: "bp_search2alnblocks(1)"
name: "bp_search2alnblocks"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_search2alnblocks/"
description: "bp_search2alnblocks – Turn SearchIO parseable reports(s) into a set of aligned blocks"
---

<p>bp_search2alnblocks – Turn SearchIO parseable reports(s) into a set of aligned blocks</p> <h2>SYNOPSIS</h2>
<pre><code>  bp_search2alnblocks --minid PERCENTID --minlen LEN --minevalue EVALUE file1.
  blast file2.blast ...&gt; out.fas</code></pre><h2>DESCRIPTION</h2>
<p>This script will parse and filter BLAST (or other formats Bio::SearchIO can parse) output and format the alignment as blocks of alignments based on the HSPs. Note this can only work if the input file parsed contains the necessary.</p>
<p>Typically this can be used to turn BLAST output into a FASTA alignment format for input into the QRNA comparative gene finder for RNA genes (E.Rivas).</p> <h2>OPTIONS</h2>
<pre> --maxevalue   Maximum E-value for an HSP
 --minevalue   Minimum E-value for an HSP 
 --minlen      Minimum length of an HSP [default 0] 
 --maxid       Maximum Percent Id [default 100]
               (to help remove sequences which are really close)
 --minid       Minimum Percent Identity for an HSP [default 0]
 -i/--input    An optional input filename (expects input on STDIN by default)
 -o/--output   An optional output filename (exports to STDOUT by default)
 -f/--format   Specify a different Search Alignment format- 
               {fasta, axt, waba, blast, blastxml} are all permitted
               although the format must have actual alignment 
               sequence for this script to work
               See L&lt;Bio::SearchIO&gt; for more information.
 -of/--outformat Output format for the alignment blocks, anything
               L&lt;Bio::AlignIO&gt; supports.
 -v/--verbose  Turn on debugging
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Jason Stajich, jason-at-bioperl-dot-org.</p>
