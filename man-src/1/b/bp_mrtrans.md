---
title: "bp_mrtrans(1)"
name: "bp_mrtrans"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_mrtrans/"
description: "bp_mrtrans – implement a transformer of alignments from protein to mrna coordinates"
---

<p>bp_mrtrans – implement a transformer of alignments from protein to mrna coordinates</p> <h2>SYNOPSIS</h2>
<pre><code>Usage:
bp_mrtrans -i inputfile -o outputfile [-if input format] [-of output format] [-s cDNA sequence database] [-sf cDNA sequence format] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>This script will convert a protein alignment back into a cDNA. Loosely based on Bill Pearson's mrtrans.</p>
<p>The options are:</p>

<pre>   -o filename          - the output filename [default STDOUT]
   -of format           - output sequence format
                          (multiple sequence alignment)
                          [default phylip]
   -i filename          - the input filename [required]
   -if format           - input sequence format
                          (multiple sequence alignment)
                          [ default clustalw]
   -s --seqdb filename  - the cDNA sequence database file
   -sf --seqformat      - the cDNA seq db format (flatfile sequence format)
   -h                   - this help menu
</pre> <h2>AUTHOR</h2>
<p>Jason Stajich, jason-at-bioperl-dot-org</p>
