---
title: "bp_make_mrna_protein(1)"
name: "bp_make_mrna_protein"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_make_mrna_protein/"
description: "bp_make_mrna_protein – Convert an input mRNA/cDNA sequence into protein"
---

<p>bp_make_mrna_protein – Convert an input mRNA/cDNA sequence into protein</p> <h2>DESCRIPTION</h2>
<p>Convert an input mRNA/cDNA sequence into protein using <b>translate()</b></p>

<pre>  -f/--frame           Specifies frame [0,1,2]
</pre>
<p>One can also specify:</p>

<pre>  -t/--terminator      Stop Codon character (defaults to '*')
  -u/--unknown         Unknown Protein character (defaults to 'X')
  -cds/--fullcds       Expected Full CDS (with start and Stop codon)
  -throwOnError        Throw error if no Full CDS (defaults to 0)
  -if/--format         Input format (defaults to FASTA/Pearson)
  -of/--format         Output format (defaults to FASTA/Pearson)
  -o/--output          Output Filename (defaults to STDOUT)
  -i/--input           Input Filename (defaults to STDIN)
  -ct/--codontable     Codon table to use (defaults to '1')
</pre>
<p>See Bio::PrimarySeq for more information on codon tables and the <b>translate()</b> method</p> <h2>AUTHOR - Jason Stajich</h2>
<pre>  Email jason-at-bioperl-dot-org
</pre>
