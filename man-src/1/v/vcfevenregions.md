---
title: "vcfevenregions(1)"
name: "vcfevenregions"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfevenregions/"
description: "vcfevenregions"
---

<p><b>vcfevenregions</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfevenregions options</code></pre><h2>DESCRIPTION</h2>
<p>Generates a list of regions, e.g. chr20:10..30 using the variant density information provided in the VCF file to ensure that the regions have even numbers of variants. This can be use to reduce the variance in runtime when dividing variant detection or genotyping by genomic coordinates.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -f, --fasta-reference REF    FASTA reference file to use to obtain primer sequences.
    -n, --number-of-regions N    The number of desired regions.
    -p, --number-of-positions N  The number of positions per region.
    -o, --offset N               Add an offset to region positioning, to avoid boundary
                                 related artifacts in downstream processing.
    -l, --overlap N              The number of sites to overlap between regions.  Default 0.
    -s, --separator SEQ          Specify string to use to separate region output.  Default '-'
Type: transformation
    </pre> </dd>
</dl> <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>not 0</b></dt> 
<dd>Failure</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vcflib</b>(1)</p>  <h2>LICENSE</h2>
<p>Copyright 2011-2024 (C) Erik Garrison and vcflib contributors. MIT licensed. Copyright 2020-2024 (C) Pjotr Prins.</p> <h2>AUTHORS</h2>
<p>Erik Garrison and vcflib contributors.</p>
