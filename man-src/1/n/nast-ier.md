---
title: "NAST-iEr(1)"
name: "nast-ier"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nast-ier/"
description: "nast-ier – NAST-based DNA alignment tool"
---

<p>nast-ier – NAST-based DNA alignment tool</p> <h2>DESCRIPTION</h2>
<p>The NAST-iEr alignment utility aligns a single raw nucleotide sequence against one or more NAST formatted sequences.</p>
<p>The alignment algorithm involves global dynamic programming profile alignment to fixed (NAST-formatted) multiply aligned template sequences without any end-gap penalty.</p>
<p>NAST-iEr is part of the microbiomeutil suite.</p> <h2>OPTIONS</h2> <h3>Required:</h3>
<dl> 
<dt><b>--query_FASTA</b></dt> 
<dd>query database in FASTA format (seqs to NAST-align)</dd>
</dl> <h3>Optional: (unless defaults are not set!)</h3>
<dl> 
<dt><b>--db_NAST</b></dt> 
<dd>reference database in NAST format (default: <i>/usr/share/microbiomeutil-data/RESOURCES/rRNA16S.gold.NAST_ALIGNED.fasta</i>)</dd> 
<dt><b>--db_FASTA</b></dt> 
<dd>reference database in FASTA format (default: <i>/usr/share/microbiomeutil-data/RESOURCES/rRNA16S.gold.fasta</i>)</dd> 
<dt><b>--num_top_hits</b></dt> 
<dd>number of top hits to use for profile-alignment (default: 10)</dd> 
<dt><b>--Evalue</b></dt> 
<dd>Evalue cutoff for top hits (default: 1e-50)</dd>
</dl> <h2>SEE ALSO</h2>
<p>http://microbiomeutil.sourceforge.net/#A_NASTiEr</p> <h2>AUTHOR</h2>
<p>This manual page was written by Andreas Tille &lt;tille@debian.org&gt; but can be freely used for any other distribution.</p>
