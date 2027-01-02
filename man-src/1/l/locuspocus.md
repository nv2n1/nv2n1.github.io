---
title: "locuspocus(1)"
name: "locuspocus"
section: "1"
letter: "l"
url: "/docs/linux/man/1-locuspocus/"
description: "locuspocus – calculate locus coordinates for the given gene annotation"
---

<p>locuspocus – calculate locus coordinates for the given gene annotation</p> <h2>SYNOPSIS</h2>
<pre><code>locuspocus [options] gff3file1 [gff3file2 gff3file3 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Basic options:</p>
<dl> 
<dt><b>-d</b>|--debug</dt> 
<dd>print detailed debugging messages to terminal (standard error)</dd> 
<dt><b>-h</b>|--help</dt> 
<dd>print this help message and exit</dd> 
<dt><b>-v</b>|--version</dt> 
<dd>print version number and exit</dd>
<dd>iLocus parsing:</dd></dl>
<dl> 
<dt><b>-l</b>|--delta: INT</dt> 
<dd>when parsing interval loci, use the following delta to extend gene loci and include potential regulatory regions; default is 500</dd> 
<dt><b>-s</b>|--skipends</dt> 
<dd>when enumerating interval loci, exclude unannotated (and presumably incomplete) iLoci at either end of the sequence</dd> 
<dt><b>-e</b>|--endsonly</dt> 
<dd>report only incomplete iLocus fragments at the unannotated ends of sequences (complement of <b>--skipends</b>)</dd> 
<dt><b>-y</b>|--skipiiloci</dt> 
<dd>do not report intergenic iLoci</dd>
<dd>Refinement options:</dd></dl>
<dl> 
<dt><b>-r</b>|--refine</dt> 
<dd>by default genes are grouped in the same iLocus if they have any overlap; 'refine' mode allows for a more nuanced handling of overlapping genes</dd> 
<dt><b>-c</b>|--cds</dt> 
<dd>use CDS rather than UTRs for determining gene overlap; implies 'refine' mode</dd> 
<dt><b>-m</b>|--minoverlap: INT</dt> 
<dd>the minimum number of nucleotides two genes must overlap to be grouped in the same iLocus; default is 1</dd>
<dd>Output options:</dd></dl>
<dl> 
<dt><b>-n</b>|--namefmt: STR</dt> 
<dd>provide a printf-style format string to override the default ID format for newly created loci; default is 'locus%lu' (locus1, locus2, etc) for loci and 'iLocus%lu' (iLocus1, iLocus2, etc) for interval loci; note the format string should include a single %lu specifier to be filled in with a long unsigned integer value</dd> 
<dt><b>-i</b>|--ilens: FILE</dt> 
<dd>create a file with the lengths of each intergenic iLocus</dd> 
<dt><b>-g</b>|--genemap: FILE</dt> 
<dd>print a mapping from each gene annotation to its corresponding locus to the given file</dd> 
<dt><b>-o</b>|--outfile: FILE</dt> 
<dd>name of file to which results will be written; default is terminal (standard output)</dd> 
<dt><b>-T</b>|--retainids</dt> 
<dd>retain original feature IDs from input files; conflicts will arise if input contains duplicated ID values</dd> 
<dt><b>-t</b>|--transmap: FILE</dt> 
<dd>print a mapping from each transcript annotation to its corresponding locus to the given file</dd> 
<dt><b>-V</b>|--verbose</dt> 
<dd>include all locus subfeatures (genes, RNAs, etc) in the GFF3 output; default includes only locus features</dd>
<dd>Input options:</dd></dl>
<dl> 
<dt><b>-f</b>|--filter: TYPE</dt> 
<dd>comma-separated list of feature types to use in constructing loci/iLoci; default is 'gene'</dd> 
<dt><b>-p</b>|--parent: CT:PT</dt> 
<dd>if a feature of type $CT exists without a parent, create a parent for this feature with type $PT; for example, mRNA:gene will create a gene feature as a parent for any top-level mRNA feature; this option can be specified multiple times</dd> 
<dt><b>-u</b>|--pseudo</dt> 
<dd>correct erroneously labeled pseudogenes</dd>
</dl>
