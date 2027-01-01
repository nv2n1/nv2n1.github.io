---
title: "gt-csa(1)"
name: "gt-csa"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-csa/"
description: "gt-csa – Transform spliced alignments from GFF3 file into consensus spliced alignments."
---

<p>gt-csa – Transform spliced alignments from GFF3 file into consensus spliced alignments.</p> <h2>SYNOPSIS</h2>
<pre><code>gt csa [option ...] [GFF3_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>-join-length</b> [<i>value</i>]</p>
<p>set join length for the spliced alignment clustering (default: 300)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-o</b> [<i>filename</i>]</p>
<p>redirect output to specified file (default: undefined)</p>
<p><b>-gzip</b> [<i>yes|no</i>]</p>
<p>write gzip compressed output file (default: no)</p>
<p><b>-bzip2</b> [<i>yes|no</i>]</p>
<p>write bzip2 compressed output file (default: no)</p>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>EXAMPLE:</h2>
<p>Let’s assume we have a GFF3 file <i>csa_example_spliced_alignments.gff3</i> containing the following four overlapping spliced alignments (represented as genes with exons as children):</p>
 <pre>##gff-version 3
##sequence-region   seq 1 290
seq .       gene    1       209     .       +       .       ID=gene1
seq .       exon    1       90      .       +       .       Parent=gene1
seq .       exon    110     190     .       +       .       Parent=gene1
seq .       exon    201     209     .       +       .       Parent=gene1
###
seq .       gene    1       290     .       +       .       ID=gene2
seq .       exon    1       90      .       +       .       Parent=gene2
seq .       exon    101     190     .       +       .       Parent=gene2
seq .       exon    201     290     .       +       .       Parent=gene2
###
seq .       gene    10      290     .       +       .       ID=gene3
seq .       exon    10      90      .       +       .       Parent=gene3
seq .       exon    110     190     .       +       .       Parent=gene3
seq .       exon    201     290     .       +       .       Parent=gene3
###
seq .       gene    181     290     .       +       .       ID=gene4
seq .       exon    181     190     .       +       .       Parent=gene4
seq .       exon    201     290     .       +       .       Parent=gene4
###</pre> <p>To compute the consensus spliced alignments we call:</p>
 <pre>$ gt csa csa_example_spliced_alignments.gff3</pre> <p>Which returns:</p>
 <pre>##gff-version 3
##sequence-region   seq 1 290
seq gt csa  gene    1       290     .       +       .       ID=gene1
seq gt csa  mRNA    1       290     .       +       .       ID=mRNA1;Parent=gene1
seq gt csa  exon    1       90      .       +       .       Parent=mRNA1
seq gt csa  exon    110     190     .       +       .       Parent=mRNA1
seq gt csa  exon    201     290     .       +       .       Parent=mRNA1
seq gt csa  mRNA    1       290     .       +       .       ID=mRNA2;Parent=gene1
seq gt csa  exon    1       90      .       +       .       Parent=mRNA2
seq gt csa  exon    101     190     .       +       .       Parent=mRNA2
seq gt csa  exon    201     290     .       +       .       Parent=mRNA2
###</pre> <p>As one can see, they have been combined into a consensus spliced alignment (represented as genes with mRNAs as children which in turn have exons as children) with two alternative splice forms. The first and the third spliced alignment have been combined into the first alternative splice form (mRNA1) and the the second and the fourth spliced alignment into the second alternative splice form (mRNA2).</p>
<p>As one can see, the second exon from the first alternative splice form is shorter than the corresponding exon from the second alternative splice form.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
