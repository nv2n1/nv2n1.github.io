---
title: "repeatmasker-recon(1)"
name: "repeatmasker-recon"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repeatmasker-recon/"
description: "repeatmasker-recon – finds repeat families from biological sequences"
---

<p>repeatmasker-recon – finds repeat families from biological sequences</p> <h2>SYNOPSIS</h2>
<pre><code>repeatmasker-recon seq_name_list_file MSP_file integer</code></pre><h2>DESCRIPTION</h2>
<p>The RECON package implements a de novo algorithm for the identification of repeat families from biological sequences.</p>
<p>The program implements an approach for the de novo identification and classification of repeat sequence families that is based on extensions to the usual approach of single linkage clustering of local pairwise alignments between genomic sequences. The extensions use multiple alignment information to define the boundaries of individual copies of the repeats and to distinguish homologous but distinct repeat element families. When tested on the human genome, this approach was able to properly identify and group known transposable elements. The program, should be useful for first-pass automatic classification of repeats in newly sequenced genomes.</p> <h2>SEE ALSO</h2>
<dl> 
 
<dd>zless /usr/share/doc/repeatmasker-recon/00README.gz</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
