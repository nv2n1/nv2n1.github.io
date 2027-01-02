---
title: "pscan_chip(1)"
name: "pscan_chip"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pscan_chip/"
description: "pscan_chip – ChIP-based identifcation of TF binding sites"
---

<p>pscan_chip – ChIP-based identifcation of TF binding sites</p> <h2>SYNOPSIS</h2>
<pre><code>pscan_chip -r region_file.bed -M matrixfile.wil -g genome [OPTIONS]</code></pre><h2>OPTIONS</h2> <h3>MANDATORY OPTIONS:</h3>
<p><b>-r</b> [regionfile] the BED file with the regions to be analyzed TFs enrichment (e.g. peaks from a ChIP-Seq experiment). PscanChIP will compute the central position of each region and consider the genomic region surrounding it in its computations. The default length of the region surrounding the center is 150bp but it can be modified using the <b>-s</b> option. For optimal results we suggest to use summits?? coordinates when available instead of peak coordinates.</p>
<p><b>-g</b> [folder] the genome folder to which the BED file refers to. The directory must contain the genome files in RAW format (one file per chromosome).</p>
<p><b>-M</b> [matrixfile] the file containing the motif matrices to be used by Pscan_ChIP.</p> <h3>OTHER OPTIONS:</h3>
<p><b>-s</b> [size] the genomic regions size, default is 150bp. Leaving the default value assures optimal results in most cases. Beware that changing the region length makes the available background file(s) inconsistent, since they were computed for regions of 150 bp. Thus, to change the genomic region size to be analyzed you will also need to produce new background file(s) for the new region size. All in all, for a normal ChIP-Seq experiment it??s better to leave this parameter untouched.</p>
<p><b>-m</b> [matrixname] use this option to select a matrix from matrixfile and make Pscan_ChIP run in single matrix mode.</p>
<p><b>-bg</b> [bgfile] Background file, needed to compute global pvalues.</p>
<p><b>-ss</b> Single strand mode.</p> <h3>OUTPUT:</h3>
<p>Output files will be written in a regionfile.res file, with regionfile being the name of the BED file passed with the <b>-r</b> parameter. When running in single matrix mode the output file will have a &quot;.ris&quot; extension instead.</p>
<p>EXAMPLES:</p>
<p>1- Running PscanChIP with a precomputed background file using Jaspar matrices and human genome (hg19):</p>
<p>pscan_chip <b>-r</b> input.bed <b>-g</b> hg19 <b>-M</b> jaspar.wil <b>-bg</b> BG/K562.jaspar.bg</p>
<p>2- Running PscanChIP in single matrix mode to obtain the position of the best matches for a given matrix within the input regions (one match per region).</p>
<p>pscan_chip <b>-r</b> input.bed <b>-g</b> hg19 <b>-M</b> jaspar.wil <b>-m</b> MA0493.1</p>
<p>3- Preparing a new background file for a custom set of matrices or for a new set of accessible genomic locations.</p>
<p>pscan_chip <b>-r</b> background.bed <b>-g</b> hg19 <b>-M</b> mymatrices.wil</p>
<p>The background.bed.res file obtained can be used as a background file for successive PscanChIP runs using the same mymatrices.wil matrices file.</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
