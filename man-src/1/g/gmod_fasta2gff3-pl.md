---
title: "gmod_fasta2gff3.pl(1)"
name: "gmod_fasta2gff3-pl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmod_fasta2gff3-pl/"
description: "$O – Convert FASTA to simple GFF3"
---

<p>$O – Convert FASTA to simple GFF3</p> <h2>SYNOPSYS</h2>
<pre>  % $O [options]
</pre> <h2>COMMAND-LINE OPTIONS</h2>
<pre>  --fasta_dir           Directory contain fasta files
                           (default: ./fasta)
  --gfffilename         Name of GFF3 file to be created
                           (default: ./out.gff)
  --type                SO type to assign to each feature
                           (default: EST)
  --source              Text to appear in source column
                           (default: .)
  --attributes          Additional tag=value pairs to appear in column 9
  --nosequence          Suppress the ##FASTA section (ie, don't
                           print DNA sequences)
</pre> <h2>DESCRIPTION</h2>
<p>This script simply takes a collection of fasta files and converts them to simple GFF3 suitable for loading into chado.</p> <h2>AUTHORS</h2>
<p>Scott Cain &lt;cain@cshl.org&gt;</p>
<p>Copyright (c) 2006</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
