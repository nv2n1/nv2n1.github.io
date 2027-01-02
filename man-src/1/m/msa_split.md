---
title: "msa_split(1)"
name: "msa_split"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msa_split/"
description: "msa_split – Partitions a multiple sequence alignment either at designated"
---

<p>msa_split – Partitions a multiple sequence alignment either at designated</p> <h2>DESCRIPTION</h2>
<p>Partitions a multiple sequence alignment either at designated columns, or according to specified category labels, and outputs sub-alignments for the partitions. Optionally splits an associated annotations file.</p> <h2>EXAMPLE</h2>
<p>(See below for details on options)</p>
<p>1. Read an alignment for a whole human chromosome from a MAF file and extract sub-alignments in 1Mb windows overlapping by 1kb. Use sufficient statistics (SS) format for output (can be used by phyloFit, phastCons, or exoniphy). Set window boundaries between alignment blocks, if possible.</p>
<dl> 
 
<dd>msa_split chr1.maf <b>--refseq</b> chr1.fa <b>--in-format</b> MAF <b>--windows</b> 1000000,1000 <b>--out-format</b> SS <b>--between-blocks</b> 5000 <b>--out-root</b> chr1</dd>
</dl>
<p>(Windows will be defined using the coordinate system of the first sequence in the alignment, assumed to be the reference sequence; output will be to chr1.1-1000000.ss, chr1.999001-1999000.ss, ...)</p>
<p>2. As in (1), but report unordered sufficient statistics (much more compact and adequate for use with phyloFit).</p>
<dl> 
 
<dd>msa_split chr1.maf <b>--refseq</b> chr1.fa <b>--in-format</b> MAF <b>--windows</b> 1000000,1000 <b>--out-format</b> SS <b>--between-blocks</b> 5000 <b>--out-root</b> chr1 <b>--unordered-ss</b></dd>
</dl>
<p>3. Extract sub-alignments of sites in conserved elements and not in conserved elements, as defined by a BED file (coordinates assumed to be for 1st sequence). Read multiple alignment in FASTA format.</p>
<dl> 
 
<dd>msa_split mydata.fa <b>--features</b> conserved.bed <b>--by-category</b> <b>--out-root</b> mydata</dd>
</dl>
<p>(Output will be to mydata.background-0.fa and mydata.bed_feature-1.fa [latter has sites of category number 1, defined by bed file] 3. Extract sub-alignments of sites in each of the three codon positions, as defined by a GFF file (coordinates assumed to be for 1st sequence). Reverse complement genes on minus strand.</p>
<dl> 
 
<dd>msa_split chr22.maf <b>--in-format</b> MAF <b>--features</b> chr22.gff <b>--by-category</b> <b>--catmap</b> &quot;NCATS 3 ; CDS 1-3&quot; <b>--do-cats</b> CDS <b>--reverse-compl</b> <b>--out-root</b> chr22 <b>--out-format</b> SS</dd>
</dl>
<p>(Output will be to chr22.cds-1.ss, chr22.cds-2.ss, chr22.cds-3.ss)</p>
<p>4. Split an alignment into pieces corresponding to the genes in a GFF file. Assume genes are defined by the tag &quot;transcript_id&quot;.</p>
<dl> 
 
<dd>msa_split cftr.fa <b>--features</b> cftr.gff <b>--by-group</b> transcript_id</dd>
</dl>
<p>5. Obtain a sub-alignment for each of a set of regulatory regions, as defined in a BED file.</p>
<dl> 
 
<dd>msa_split chr22.maf <b>--in-format</b> MAF <b>--refseq</b> chr22.fa <b>--features</b> chr22.reg.bed <b>--for-features</b> <b>--out-root</b> chr22.reg</dd>
</dl> <h2>OPTIONS</h2> <h3>Splitting options</h3>
<p><b>--windows</b>, <b>-w</b> &lt;win_size,win_overlap&gt;</p>
<dl> 
 
<dd>Split the alignment into &quot;windows&quot; of size &lt;win_size&gt; bases, overlapping by &lt;win_overlap&gt;.</dd>
</dl>
<p><b>--by-category</b>, <b>-L</b></p>
<dl> 
 
<dd>(Requires <b>--features</b>) Split by category, as defined by annotations file and (optionally) category map (see <b>--catmap</b>)</dd>
</dl>
<p><b>--by-group</b>, <b>-P</b> &lt;tag&gt;</p>
<dl> 
 
<dd>(Requires <b>--features</b>) Split by groups in annotation file, as defined by specified tag. Splits midway between every pair of consecutive groups. Features will be sorted by group. There should be no overlapping features (see 'refeature <b>--unique</b>').</dd>
</dl>
<p><b>--for-features</b>, <b>-F</b> (Requires <b>--features</b>) Extract section of alignment corresponding to every feature. There will be no output for regions not covered by features.</p>
<p><b>--by-index</b>, <b>-p</b> &lt;indices&gt; List of explicit indices at which to split alignment (comma-separated). If the list of indices is &quot;10,20&quot;, then sub-alignments will be output for sites 1-9, 10-19, and 20-&lt;msa_len&gt;. Note that the indices are relative to the input alignment, and not necessarily in genomic coordinates.</p>
<p><b>--npartitions</b>, <b>-n</b> &lt;number&gt;</p>
<dl> 
 
<dd>Split alignment equally into specified number of partitions.</dd>
</dl>
<p><b>--between-blocks</b>, <b>-B</b> &lt;radius&gt; (Not for use with <b>--by-category</b> or <b>--for-features</b>) Try to partition at sites between alignment blocks. Assumes a reference sequence alignment, with the first sequence as the reference seq (as created by multiz). Blocks of 30 sites with gaps in all sequences but the reference seq are assumed to indicate boundaries between alignment blocks. Partition indices will not be moved more than &lt;radius&gt; sites.</p>
<p><b>--features</b>, <b>-g</b> &lt;fname&gt;</p>
<dl> 
 
<dd>(For use with <b>--by-category</b>, <b>--by-group</b>, <b>--for-features</b>, or <b>--windows</b>) Annotations file. May be GFF, BED, or genepred format. Coordinates are assumed to be in the coordinate frame of the first sequence in the alignment (assumed to be the reference sequence).</dd>
</dl>
<p><b>--catmap</b>, <b>-c</b> &lt;fname&gt;|&lt;string&gt; (Optionally use with <b>--by-category</b>) Mapping of feature types to category numbers. Can either give a filename or an &quot;inline&quot; description of a simple category map, e.g., <b>--catmap</b> &quot;NCATS = 3 ; CDS 1-3&quot; or <b>--catmap</b> &quot;NCATS = 1 ; UTR 1&quot;.</p>
<p><b>--refidx</b>, <b>-d</b> &lt;frame_index&gt;</p>
<dl> 
 
<dd>(For use with <b>--windows</b> or <b>--by-index</b>) Index of frame of reference for split indices. Default is 1 (1st sequence assumed reference).</dd>
</dl> <h2>File names &amp; formats, type of output, etc.</h2>
<p><b>--in-format</b>, <b>-i</b> FASTA|PHYLIP|MPM|MAF|SS Input alignment file format. Default is to guess format from</p>
<dl> 
 
<dd>file contents.</dd>
</dl>
<p><b>--refseq</b>, <b>-M</b> &lt;fname&gt;</p>
<dl> 
 
<dd>(For use with <b>--in-format</b> MAF) Name of file containing reference sequence, in FASTA format.</dd>
</dl>
<p><b>--out-format</b>, <b>-o</b> FASTA|PHYLIP|MPM|SS Output alignment file format. Default is FASTA.</p>
<p><b>--out-root</b>, <b>-r</b> &lt;name&gt; Filename root for output files (default &quot;msa_split&quot;).</p>
<p><b>--sub-features</b>, <b>-f</b> (For use with <b>--features</b>) Output subsets of features corresponding to subalignments. Features overlapping partition boundaries will be discarded. Not permitted with</p>
<p><b>--by-category</b>.</p>
<p><b>--reverse-compl</b>, <b>-s</b></p>
<dl> 
 
<dd>Reverse complement all segments having at least one feature on the reverse strand and none on the positive strand. For use with <b>--by-group</b>. Can also be used with <b>--by-category</b> to ensure all sites in a category are represented in the same strand orientation.</dd>
</dl>
<p><b>--gap-strip</b>, <b>-G</b> ALL|ANY|&lt;seqno&gt;</p>
<dl> 
 
<dd>Strip columns in output alignments containing all gaps, any gaps, or gaps in the specified sequence (&lt;seqno&gt;; indexing begins with one). Default is not to strip any columns.</dd>
</dl>
<p><b>--seqs</b>, <b>-l</b> &lt;seq_list&gt; Include only specified sequences in output. Indicate by</p>
<dl> 
 
<dd>sequence number or name (numbering starts with 1 and is evaluated *after* <b>--order</b> is applied).</dd>
</dl>
<p><b>--exclude</b>, <b>-x</b> Exclude rather than include specified sequences.</p>
<p><b>--order</b>, <b>-O</b> &lt;name_list&gt;</p>
<dl> 
 
<dd>Change order of rows in alignment to match sequence names specified in name_list. If a name appears in name_list but not in the alignment, a row of gaps will be inserted.</dd>
</dl>
<p><b>--min-informative</b>, <b>-I</b> &lt;n&gt;</p>
<dl> 
 
<dd>Only output alignments having at least &lt;n&gt; informative sites (sites at which at least two non-gap and non-N gaps are present).</dd>
</dl>
<p><b>--do-cats</b>, <b>-C</b> &lt;cat_list&gt; (For use with <b>--by-category</b>) Output sub-alignments for only the specified categories (column-delimited list).</p>
<p><b>--tuple-size</b>, <b>-T</b> &lt;tuple_size&gt;</p>
<dl> 
 
<dd>(for use with <b>--by-category</b> or <b>--out-format</b> SS) Size of tuples of columns to consider in downstream analysis (e.g., with context-dependent phylogenetic models; see 'phyloFit'). With <b>--by-category</b>, insert tuple_size-1 columns of missing data between sites that were not adjacent in the original alignment, to avoid creating artificial context. With <b>--out-format</b> SS, express sufficient statistics in terms of tuples of specified size.</dd>
</dl>
<p><b>--unordered-ss</b>, <b>-z</b> (For use with <b>--out-format</b> SS) Suppress the portion of the sufficient statistics concerned with the order in which columns appear.</p>
<p><b>--summary</b>, <b>-S</b></p>
<dl> 
 
<dd>Output summary of each output alignment to a file with suffix &quot;.sum&quot; (includes base frequencies and numbers of gapped columns).</dd>
</dl> <h3>Other</h3>
<p><b>--quiet</b>, <b>-q</b> Proceed quietly.</p>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this help message.</dd>
</dl>
