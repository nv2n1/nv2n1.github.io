---
title: "bp_seqret(1)"
name: "bp_seqret"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_seqret/"
description: "bp_seqret – bioperl implementation of sequence fetch from local db (like EMBOSS seqret)"
---

<p>bp_seqret – bioperl implementation of sequence fetch from local db (like EMBOSS seqret)</p> <h2>USAGE</h2>
<p>bp_seqret [-f/--format outputformat] [-o/--out/--outfile outfile] [-d/--db dbname] [-i/--id/-s/--seqname seqname1]</p>
<p>Example usage:</p>

<pre>   bp_seqret -f fasta -db db.fa -i seq1 -i seq2 &gt; output.fas
   bp_seqret db.fa:seq1 output.fas
   bp_seqret db.fa:seq1 -o output.fas
   bp_seqret -db db.fa -o output.fas seq1 seq2 seq3
   bp_seqret -db db.fa seq1 seq2 seq3 output.fas
   bp_seqret -db db.fa seq1 seq2 seq3 - &gt; output.fas
</pre>
<p>The DB is expected to be a Fasta formatted sequence file with multiple sequences.</p>
<p>Output format is Fasta by default.</p>
<p>If no output filename is provided then output is written to STDOUT. Providing '-' as the output filename will accomplish the same thing.</p> <h2>AUTHOR</h2>
<p>Jason Stajich jason_AT_bioperl-dot-org</p>
