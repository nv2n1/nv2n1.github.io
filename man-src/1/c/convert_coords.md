---
title: "convert_coords(1)"
name: "convert_coords"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convert_coords/"
description: "convert_coords – converts coordinates of features in a GFF file according to a multiple alignment"
---

<p>convert_coords – converts coordinates of features in a GFF file according to a multiple alignment</p> <h2>DESCRIPTION</h2>
<p>Converts coordinates of features in a GFF file according to a multiple alignment. Will map from the coordinate system of any sequence to any other sequence; can also map to or from the coordinate system of the entire alignment. In addition, supports translation of coordinates by specified offset.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b> &lt;msa_fname&gt;</dt> 
<dd>(required) Name of file in which alignment is defined.</dd> 
<dt><b>-f</b> &lt;gff_fname&gt;</dt> 
<dd>(required) Name of file in which features are defined (GFF).</dd> 
<dt><b>-s</b> &lt;src_frame&gt;</dt> 
<dd>Index of frame of reference for feature coordinates, as defined in the GFF file. Use an integer 1-N (if N seqs) or 0 to indicate the coordinate system of the alignment as a whole. Default behavior is to match features with alignment sequences by name (feature by feature). <b>-d</b> &lt;dest_frame&gt; Index of destination frame of reference. Default is 0 (whole MSA). <b>-p</b> &lt;coord_off&gt; Positive coordinate offset. This value will be added to all coordinates. Useful when the alignment (or sequence) for which the coordinates are specified is a sub-alignment of yours. <b>-n</b> &lt;coord_off&gt; Negative coordinate offset. This value will be subtracted from all coordinates. Useful when your alignment is a sub-alignment of the alignment (or sequence) for which the coordinates are specified. <b>-i</b> FASTA|PHYLIP|MPM|SS Alignment format. Default is to guess format from file contents</dd>
</dl>
