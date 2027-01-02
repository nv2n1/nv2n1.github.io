---
title: "ataqv(1)"
name: "ataqv"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ataqv/"
description: "ataqv – QC metrics for ATAC-seq data"
---

<p>ataqv – QC metrics for ATAC-seq data</p> <h2>DESCRIPTION</h2>
<p>ataqv 1.3.1: QC metrics for ATAC-seq data</p>
<p>Usage:</p>
<p>ataqv [options] organism alignment-file</p> <h3>where:</h3>
<dl> 
 
<dd>organism is the subject of the experiment, which determines the list of autosomes (see &quot;Reference Genome Configuration&quot; below).</dd> 
 
<dd>alignment-file is a BAM file with duplicate reads marked.</dd>
</dl>
<p>Basic options <b>-------------</b></p>
<p><b>--help</b>: show this usage message. <b>--verbose</b>: show more details and progress updates. <b>--version</b>: print the version of the program. <b>--threads</b> &lt;n&gt;: the maximum number of threads to use (right now, only for calculating TSS enrichment).</p>
<p>Optional Input <b>--------------</b></p>
<p><b>--peak-file</b> &quot;file name&quot;</p>
<dl> 
 
<dd>A BED file of peaks called for alignments in the BAM file. Specify &quot;auto&quot; to use the BAM file name with &quot;.peaks&quot; appended, or if the BAM file contains read groups, to assume each read group has a peak file whose name is the read group ID with &quot;.peaks&quot; appended. If you specify a single filename instead of &quot;auto&quot; with read groups, the same peaks will be used for all reads <b>--</b> be sure this is what you want.</dd>
</dl>
<p><b>--tss-file</b> &quot;file name&quot;</p>
<dl> 
 
<dd>A BED file of transcription start sites for the experiment organism. If supplied, a TSS enrichment score will be calculated according to the ENCODE data standards. This calculation requires that the BAM file of alignments be indexed.</dd>
</dl>
<p><b>--tss-extension</b> &quot;size&quot;</p>
<dl> 
 
<dd>If a TSS enrichment score is requested, it will be calculated for a region of &quot;size&quot; bases to either side of transcription start sites. The default is 1000bp.</dd>
</dl>
<p><b>--excluded-region-file</b> &quot;file name&quot;</p>
<dl> 
 
<dd>A BED file containing excluded regions. Peaks or TSS overlapping these will be ignored. May be given multiple times.</dd>
</dl>
<p>Output <b>------</b></p>
<p><b>--metrics-file</b> &quot;file name&quot;</p>
<dl> 
 
<dd>The JSON file to which metrics will be written. The default filename will be based on the BAM file, with the suffix &quot;.ataqv.json&quot;.</dd>
</dl>
<p><b>--log-problematic-reads</b></p>
<dl> 
 
<dd>If given, problematic reads will be logged to a file per read group, with names derived from the read group IDs, with &quot;.problems&quot; appended. If no read groups are found, the reads will be written to one file named after the BAM file.</dd>
</dl>
<p><b>--less-redundant</b></p>
<dl> 
 
<dd>If given, output a subset of metrics that should be less redundant. If this flag is used, the same flag should be passed to mkarv when making the viewer.</dd>
</dl>
<p>Metadata <b>--------</b></p>
<p>The following options provide metadata to be included in the metrics JSON file. They make it easier to compare results in the ataqv web interface.</p>
<p><b>--name</b> &quot;name&quot;</p>
<dl> 
 
<dd>A label to be used for the metrics when there are no read groups. If there are read groups, each will have its metrics named using its ID field. With no read groups and no <b>--name</b> given, your metrics will be named after the alignment file.</dd>
</dl>
<p><b>--ignore-read-groups</b></p>
<dl> 
 
<dd>Even if read groups are present in the BAM file, ignore them and combine metrics for all reads under a single sample and library named with the <b>--name</b> option. This also implies that a single peak file will be used for all reads; see the <b>--peak</b> option.</dd>
</dl>
<p><b>--nucleus-barcode-tag</b> &quot;nucleus_barcode_tag&quot;</p>
<dl> 
 
<dd>Data is single-nucleus, with the barcode stored in this BAM tag. In this case, metrics will be collected per barcode.</dd>
</dl>
<p><b>--description</b> &quot;description&quot;</p>
<dl> 
 
<dd>A short description of the experiment.</dd>
</dl>
<p><b>--url</b> &quot;URL&quot;</p>
<dl> 
 
<dd>A URL for more detail on the experiment (perhaps using a DOI).</dd>
</dl>
<p><b>--library-description</b> &quot;description&quot;</p>
<dl> 
 
<dd>Use this description for all libraries in the BAM file, instead of using the DS field from each read group.</dd>
</dl>
<p>Reference Genome Configuration <b>------------------------------</b></p>
<p>ataqv includes lists of autosomes for several organisms:</p>
<dl> 
<dt>Organism</dt> 
<dd>Autosomal References</dd>
</dl>
<p><b>-------</b> <b>------------------</b></p>
<dl> 
<dt>fly</dt> 
<dd>2R 2L 3R 3L 4</dd> 
<dt>human</dt> 
<dd>1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22</dd> 
<dt>mouse</dt> 
<dd>1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19</dd> 
<dt>rat</dt> 
<dd>1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20</dd> 
<dt>worm</dt> 
<dd>I II III IV V</dd> 
<dt>yeast</dt> 
<dd>I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI</dd>
<dd>The default autosomal reference lists contain names with &quot;chr&quot; prefixes (&quot;chr1&quot;) and without (&quot;1&quot;). If you need a different set of autosomes, you can supply a list with <b>--autosomal-reference-file</b>.</dd></dl>
<p><b>--autosomal-reference-file</b> &quot;file name&quot;</p>
<dl> 
 
<dd>A file containing autosomal reference names, one per line. The names must match the reference names in the alignment file exactly, or the metrics based on counts of autosomal alignments will be wrong.</dd>
</dl>
<p><b>--mitochondrial-reference-name</b> &quot;name&quot;</p>
<dl> 
 
<dd>If the reference name for mitochondrial DNA in your alignment file is not &quot;chrM&quot;,. use this option to supply the correct name. Again, if this name is wrong, all the measurements involving mitochondrial alignments will be wrong.</dd>
</dl>
