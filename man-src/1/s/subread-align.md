---
title: "subread-align(1)"
name: "subread-align"
section: "1"
letter: "s"
url: "/docs/linux/man/1-subread-align/"
description: "subread-align – toolkit for processing next-gen sequencing data"
---

<p>subread-align – toolkit for processing next-gen sequencing data</p> <h2>DESCRIPTION</h2>
<p>Version 2.0.4</p>
<p>Usage:</p>
<p>./subread-align [options] <b>-i</b> &lt;index_name&gt; <b>-r</b> &lt;input&gt; <b>-t</b> &lt;type&gt; <b>-o</b> &lt;output&gt;</p>
<p>## Mandatory arguments:</p>
<dl> 
<dt><b>-i</b> &lt;string&gt;</dt> 
<dd>Base name of the index.</dd> 
<dt><b>-r</b> &lt;string&gt;</dt> 
<dd>Name of an input read file. If paired-end, this should be the first read file (typically containing &quot;R1&quot;in the file name) and the second should be provided via &quot;-R&quot;. Acceptable formats include gzipped FASTQ, FASTQ, gzipped FASTA and FASTA. These formats are identified automatically.</dd> 
<dt><b>-t</b> &lt;int&gt;</dt> 
<dd>Type of input sequencing data. Its values include 0: RNA-seq data 1: genomic DNA-seq data.</dd>
</dl>
<p>## Optional arguments: # input reads and output</p>
<dl> 
<dt><b>-o</b> &lt;string&gt;</dt> 
<dd>Name of an output file. By default, the output is in BAM format. Omitting this option makes the output be written to STDOUT.</dd> 
<dt><b>-R</b> &lt;string&gt;</dt> 
<dd>Name of the second read file in paired-end data (typically containing &quot;R2&quot; the file name).</dd> 
<dt><b>--SAMinput</b></dt> 
<dd>Input reads are in SAM format.</dd> 
<dt><b>--BAMinput</b></dt> 
<dd>Input reads are in BAM format.</dd> 
<dt><b>--SAMoutput</b></dt> 
<dd>Save mapping results in SAM format.</dd>
</dl>
<p># Phred offset</p>
<dl> 
<dt><b>-P</b> &lt;3:6&gt;</dt> 
<dd>Offset value added to the Phred quality score of each read base. '3' for phred+33 and '6' for phred+64. '3' by default.</dd>
</dl>
<p># thresholds for mapping</p>
<dl> 
<dt><b>-n</b> &lt;int&gt;</dt> 
<dd>Number of selected subreads, 10 by default.</dd> 
<dt><b>-m</b> &lt;int&gt;</dt> 
<dd>Consensus threshold for reporting a hit (minimal number of subreads that map in consensus) . If paired-end, this gives the consensus threshold for the anchor read (anchor read receives more votes than the other read in the same pair). 3 by default</dd> 
<dt><b>-p</b> &lt;int&gt;</dt> 
<dd>Consensus threshold for the non- anchor read in a pair. 1 by default.</dd> 
<dt><b>-M</b> &lt;int&gt;</dt> 
<dd>Maximum number of mis-matched bases allowed in each reported alignment. 3 by default. Mis-matched bases found in softclipped bases are not counted.</dd>
</dl>
<p># unique mapping and multi-mapping</p>
<dl> 
<dt><b>--multiMapping</b></dt> 
<dd>Report multi-mapping reads in addition to uniquely mapped reads. Use &quot;-B&quot; to set the maximum number of equally-best alignments to be reported.</dd> 
<dt><b>-B</b> &lt;int&gt;</dt> 
<dd>Maximum number of equally-best alignments to be reported for a multi-mapping read. Equally-best alignments have the same number of mis-matched bases. 1 by default.</dd>
</dl>
<p># indel detection</p>
<dl> 
<dt><b>-I</b> &lt;int&gt;</dt> 
<dd>Maximum length (in bp) of indels that can be detected. 5 by default. Indels of up to 200bp long can be detected.</dd> 
<dt><b>--complexIndels</b></dt> 
<dd>Detect multiple short indels that are in close proximity (they can be as close as 1bp apart from each other).</dd>
</dl>
<p># read trimming</p>
<dl> 
<dt><b>--trim5</b> &lt;int&gt;</dt> 
<dd>Trim off &lt;int&gt; number of bases from 5' end of each read. 0 by default.</dd> 
<dt><b>--trim3</b> &lt;int&gt;</dt> 
<dd>Trim off &lt;int&gt; number of bases from 3' end of each read. 0 by default.</dd>
</dl>
<p># distance and orientation of paired end reads</p>
<dl> 
<dt><b>-d</b> &lt;int&gt;</dt> 
<dd>Minimum fragment/insert length, 50bp by default.</dd> 
<dt><b>-D</b> &lt;int&gt;</dt> 
<dd>Maximum fragment/insert length, 600bp by default.</dd> 
<dt><b>-S</b> &lt;ff:fr:rf&gt;</dt> 
<dd>Orientation of first and second reads, 'fr' by default ( forward/reverse).</dd>
</dl>
<p># number of CPU threads</p>
<dl> 
<dt><b>-T</b> &lt;int&gt;</dt> 
<dd>Number of CPU threads used, 1 by default.</dd>
</dl>
<p># read group</p>
<dl> 
<dt><b>--rg-id</b> &lt;string&gt;</dt> 
<dd>Add read group ID to the output.</dd> 
<dt><b>--rg</b> &lt;string&gt;</dt> 
<dd>Add &lt;tag:value&gt; to the read group (RG) header in the output.</dd>
</dl>
<p># read order</p>
<dl> 
<dt><b>--keepReadOrder</b></dt> 
<dd>Keep order of reads in BAM output the same as that in the input file. Reads from the same pair are always placed next to each other no matter this option is specified or not.</dd> 
<dt><b>--sortReadsByCoordinates</b> Output location-sorted reads. This option is</dt> 
<dd>applicable for BAM output only. A BAI index file is also generated for each BAM file so the BAM files can be directly loaded into a genome browser.</dd>
</dl>
<p># color space reads</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Convert color-space read bases to base-space read bases in the mapping output. Note that read mapping is performed at color-space.</dd>
</dl>
<p># dynamic programming</p>
<dl> 
<dt><b>--DPGapOpen</b> &lt;int&gt; Penalty for gap opening in short indel detection. <b>-1</b> by</dt> 
<dd>default.</dd> 
<dt><b>--DPGapExt</b> &lt;int&gt;</dt> 
<dd>Penalty for gap extension in short indel detection. 0 by default.</dd> 
<dt><b>--DPMismatch</b> &lt;int&gt; Penalty for mismatches in short indel detection. 0 by</dt> 
<dd>default.</dd> 
<dt><b>--DPMatch</b> &lt;int&gt;</dt> 
<dd>Score for matched bases in short indel detection. 2 by default.</dd>
</dl>
<p># detect structural variants</p>
<dl> 
<dt><b>--sv</b></dt> 
<dd>Detect structural variants (eg. long indel, inversion, duplication and translocation) and report breakpoints. Refer to Users Guide for breakpoint reporting.</dd>
</dl>
<p># gene annotation</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Name of an annotation file (gzipped file is accepted). GTF/GFF format by default. See <b>-F</b> option for more format information.</dd> 
<dt><b>-F</b></dt> 
<dd>Specify format of the provided annotation file. Acceptable formats include 'GTF' (or compatible GFF format) and 'SAF'. 'GTF' by default. For SAF format, please refer to Users Guide.</dd> 
<dt><b>-A</b></dt> 
<dd>Provide a chromosome name alias file to match chr names in annotation with those in the reads. This should be a twocolumn comma-delimited text file. Its first column should include chr names in the annotation and its second column should include chr names in the index. Chr names are case sensitive. No column header should be included in the file.</dd> 
<dt><b>--gtfFeature</b> &lt;string&gt;</dt> 
<dd>Specify feature type in GTF annotation. 'exon' by default. Features used for read counting will be extracted from annotation using the provided value.</dd> 
<dt><b>--gtfAttr</b> &lt;string&gt;</dt> 
<dd>Specify attribute type in GTF annotation. 'gene_id' by default. Meta-features used for read counting will be extracted from annotation using the provided value.</dd>
</dl>
<p># others</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Output version of the program.</dd>
</dl>
<p>Refer to Users Manual for detailed description to the arguments.</p> <h2>AUTHOR</h2><p> This manpage was written by Alexandre Mestiashvili for the Debian distribution and <br/> can be used for any other usage of the program.</p>
