---
title: "dlessP(1)"
name: "dlessp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlessp/"
description: "dlessP – Computes various p-values and other stats of interest for dless"
---

<p>dlessP – Computes various p-values and other stats of interest for dless</p> <h2>DESCRIPTION</h2>
<p>Computes various p-values and other stats of interest for dless predictions and writes them to a tab-delimited file. The 'alignment' and 'tree.mod' arguments should be as given to DLESS, and 'predictions.gff' should be the output of DLESS.</p> <h2>OPTIONS</h2>
<p><b>--msa-format</b>, <b>-i</b> FASTA|PHYLIP|MPM|MAF|SS</p>
<dl> 
 
<dd>Alignment format (default is to guess format from file contents). Note that the program msa_view can be used for conversion.</dd>
</dl>
<p><b>--refseq</b>, <b>-M</b> &lt;fname&gt; (for use with <b>--msa-format</b> MAF) Read the complete text of the reference sequence from &lt;fname&gt; (FASTA format) and combine it with the contents of the MAF file to produce a complete, ordered representation of the alignment. The reference sequence of the MAF file is assumed to be the one that appears first in each block.</p>
<p><b>--refidx</b>, <b>-r</b> &lt;refseq_idx&gt; Use coordinate frame of specified sequence in output. Default value is 1, first sequence in alignment; 0 indicates coordinate frame of entire multiple alignment.</p>
<p><b>--timing</b>, <b>-t</b> &lt;file&gt;</p>
<dl> 
 
<dd>Write timing data to &lt;file&gt;.</dd>
</dl>
<p><b>--html</b>, <b>-H</b> &lt;dirname&gt; Create a directory and write one HTML file into it per DLESS prediction, giving the stats for that prediction.</p>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Show this help message and exit.</dd>
</dl>
