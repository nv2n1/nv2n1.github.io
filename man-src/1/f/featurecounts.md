---
title: "featureCounts(1)"
name: "featurecounts"
section: "1"
letter: "f"
url: "/docs/linux/man/1-featurecounts/"
description: "featureCounts – toolkit for processing next-gen sequencing data"
---

<p>featureCounts – toolkit for processing next-gen sequencing data</p> <h2>SYNOPSIS</h2>
<pre><code>featureCounts [options] -a &lt;annotation_file&gt; -o &lt;output_file&gt; input_file1 [input_file2] ...</code></pre><h2>DESCRIPTION</h2>
<p>Version 2.0.4</p>
<p>## Mandatory arguments:</p>
<dl> 
<dt><b>-a</b> &lt;string&gt;</dt> 
<dd>Name of an annotation file. GTF/GFF format by default. See <b>-F</b> option for more format information. Inbuilt annotations (SAF format) is available in 'annotation' directory of the package. Gzipped file is also accepted.</dd> 
<dt><b>-o</b> &lt;string&gt;</dt> 
<dd>Name of output file including read counts. A separate file including summary statistics of counting results is also included in the output ('&lt;string&gt;.summary'). Both files are in tab delimited format.</dd> 
<dt>input_file1 [input_file2] ...</dt> 
<dd>A list of SAM or BAM format files. They can be</dd> 
<dt>either name or location sorted. If no files provided,</dt> 
<dd>&lt;stdin&gt; input is expected. Location-sorted paired-end reads are automatically sorted by read names.</dd>
</dl>
<p>## Optional arguments: # Annotation</p>
<dl> 
<dt><b>-F</b> &lt;string&gt;</dt> 
<dd>Specify format of the provided annotation file. Acceptable formats include 'GTF' (or compatible GFF format) and 'SAF'. 'GTF' by default. For SAF format, please refer to Users Guide.</dd> 
<dt><b>-t</b> &lt;string&gt;</dt> 
<dd>Specify feature type(s) in a GTF annotation. If multiple types are provided, they should be separated by ',' with no space in between. 'exon' by default. Rows in the annotation with a matched feature will be extracted and used for read mapping.</dd> 
<dt><b>-g</b> &lt;string&gt;</dt> 
<dd>Specify attribute type in GTF annotation. 'gene_id' by default. Meta-features used for read counting will be extracted from annotation using the provided value.</dd> 
<dt><b>--extraAttributes</b></dt> 
<dd>Extract extra attribute types from the provided GTF annotation and include them in the counting output. These attribute types will not be used to group features. If more than one attribute type is provided they should be separated by comma.</dd> 
<dt><b>-A</b> &lt;string&gt;</dt> 
<dd>Provide a chromosome name alias file to match chr names in annotation with those in the reads. This should be a twocolumn comma-delimited text file. Its first column should include chr names in the annotation and its second column should include chr names in the reads. Chr names are case sensitive. No column header should be included in the file.</dd>
</dl>
<p># Level of summarization</p>
<dl> 
<dt><b>-f</b></dt> 
<dd>Perform read counting at feature level (eg. counting reads for exons rather than genes).</dd>
</dl>
<p># Overlap between reads and features</p>
<dl> 
<dt><b>-O</b></dt> 
<dd>Assign reads to all their overlapping meta-features (or features if <b>-f</b> is specified).</dd> 
<dt><b>--minOverlap</b> &lt;int&gt;</dt> 
<dd>Minimum number of overlapping bases in a read that is required for read assignment. 1 by default. Number of overlapping bases is counted from both reads if paired end. If a negative value is provided, then a gap of up to specified size will be allowed between read and the feature that the read is assigned to.</dd> 
<dt><b>--fracOverlap</b> &lt;float&gt; Minimum fraction of overlapping bases in a read that is</dt> 
<dd>required for read assignment. Value should be within range [0,1]. 0 by default. Number of overlapping bases is counted from both reads if paired end. Both this option and '--minOverlap' option need to be satisfied for read assignment.</dd> 
<dt><b>--fracOverlapFeature</b> &lt;float&gt; Minimum fraction of overlapping bases in a</dt> 
<dd>feature that is required for read assignment. Value should be within range [0,1]. 0 by default.</dd> 
<dt><b>--largestOverlap</b></dt> 
<dd>Assign reads to a meta-feature/feature that has the largest number of overlapping bases.</dd> 
<dt><b>--nonOverlap</b> &lt;int&gt;</dt> 
<dd>Maximum number of non-overlapping bases in a read (or a read pair) that is allowed when being assigned to a feature. No limit is set by default.</dd> 
<dt><b>--nonOverlapFeature</b> &lt;int&gt; Maximum number of non-overlapping bases in a feature</dt> 
<dd>that is allowed in read assignment. No limit is set by default.</dd> 
<dt><b>--readExtension5</b> &lt;int&gt; Reads are extended upstream by &lt;int&gt; bases from their</dt> 
<dd>5' end.</dd> 
<dt><b>--readExtension3</b> &lt;int&gt; Reads are extended upstream by &lt;int&gt; bases from their</dt> 
<dd>3' end.</dd> 
<dt><b>--read2pos</b> &lt;5:3&gt;</dt> 
<dd>Reduce reads to their 5' most base or 3' most base. Read counting is then performed based on the single base the read is reduced to.</dd>
</dl>
<p># Multi-mapping reads</p>
<dl> 
<dt><b>-M</b></dt> 
<dd>Multi-mapping reads will also be counted. For a multimapping read, all its reported alignments will be counted. The 'NH' tag in BAM/SAM input is used to detect multi-mapping reads.</dd>
</dl>
<p># Fractional counting</p>
<dl> 
<dt><b>--fraction</b></dt> 
<dd>Assign fractional counts to features. This option must be used together with '-M' or '-O' or both. When '-M' is specified, each reported alignment from a multi-mapping read (identified via 'NH' tag) will carry a fractional count of 1/x, instead of 1 (one), where x is the total number of alignments reported for the same read. When '-O' is specified, each overlapping feature will receive a fractional count of 1/y, where y is the total number of features overlapping with the read. When both '-M' and '-O' are specified, each alignment will carry a fractional count of 1/(x*y).</dd>
</dl>
<p># Read filtering</p>
<dl> 
<dt><b>-Q</b> &lt;int&gt;</dt> 
<dd>The minimum mapping quality score a read must satisfy in order to be counted. For paired-end reads, at least one end should satisfy this criteria. 0 by default.</dd> 
<dt><b>--splitOnly</b></dt> 
<dd>Count split alignments only (ie. alignments with CIGAR string containing 'N'). An example of split alignments is exon-spanning reads in RNA-seq data.</dd> 
<dt><b>--nonSplitOnly</b></dt> 
<dd>If specified, only non-split alignments (CIGAR strings do not contain letter 'N') will be counted. All the other alignments will be ignored.</dd> 
<dt><b>--primary</b></dt> 
<dd>Count primary alignments only. Primary alignments are identified using bit 0x100 in SAM/BAM FLAG field.</dd> 
<dt><b>--ignoreDup</b></dt> 
<dd>Ignore duplicate reads in read counting. Duplicate reads are identified using bit Ox400 in BAM/SAM FLAG field. The whole read pair is ignored if one of the reads is a duplicate read for paired end data.</dd>
</dl>
<p># Strandness</p>
<dl> 
<dt><b>-s</b> &lt;int or string&gt;</dt> 
<dd>Perform strand-specific read counting. A single integer value (applied to all input files) or a string of commaseparated values (applied to each corresponding input file) should be provided. Possible values include: 0 (unstranded), 1 (stranded) and 2 (reversely stranded). Default value is 0 (ie. unstranded read counting carried out for all input files).</dd>
</dl>
<p># Exon-exon junctions</p>
<dl> 
<dt><b>-J</b></dt> 
<dd>Count number of reads supporting each exon-exon junction. Junctions were identified from all the exon-spanning reads in the input (containing 'N' in CIGAR string). Counting results are saved to a file named '&lt;output_file&gt;.jcounts'</dd> 
<dt><b>-G</b> &lt;string&gt;</dt> 
<dd>Provide the name of a FASTA-format file that contains the reference sequences used in read mapping that produced the provided SAM/BAM files. This optional argument can be used with '-J' option to improve read counting for junctions.</dd>
</dl>
<p># Parameters specific to paired end reads</p>
<dl> 
<dt><b>-p</b></dt> 
<dd>If specified, libraries are assumed to contain paired-end reads. For any library that contains paired-end reads, the 'countReadPairs' parameter controls if read pairs or reads should be counted.</dd> 
<dt><b>--countReadPairs</b></dt> 
<dd>If specified, fragments (or templates) will be counted instead of reads. This option is only applicable for paired-end reads. For single-end data, it is ignored.</dd> 
<dt><b>-B</b></dt> 
<dd>Only count read pairs that have both ends aligned.</dd> 
<dt><b>-P</b></dt> 
<dd>Check validity of paired-end distance when counting read pairs. Use <b>-d</b> and <b>-D</b> to set thresholds.</dd> 
<dt><b>-d</b> &lt;int&gt;</dt> 
<dd>Minimum fragment/template length, 50 by default.</dd> 
<dt><b>-D</b> &lt;int&gt;</dt> 
<dd>Maximum fragment/template length, 600 by default.</dd> 
<dt><b>-C</b></dt> 
<dd>Do not count read pairs that have their two ends mapping to different chromosomes or mapping to same chromosome but on different strands.</dd> 
<dt><b>--donotsort</b></dt> 
<dd>Do not sort reads in BAM/SAM input. Note that reads from the same pair are required to be located next to each other in the input.</dd>
</dl>
<p># Number of CPU threads</p>
<dl> 
<dt><b>-T</b> &lt;int&gt;</dt> 
<dd>Number of the threads. 1 by default.</dd>
</dl>
<p># Read groups</p>
<dl> 
<dt><b>--byReadGroup</b></dt> 
<dd>Assign reads by read group. &quot;RG&quot; tag is required to be present in the input BAM/SAM files.</dd>
</dl>
<p># Long reads</p>
<dl> 
<dt><b>-L</b></dt> 
<dd>Count long reads such as Nanopore and PacBio reads. Long read counting can only run in one thread and only reads (not read-pairs) can be counted. There is no limitation on the number of 'M' operations allowed in a CIGAR string in long read counting.</dd>
</dl>
<p># Assignment results for each read</p>
<dl> 
<dt><b>-R</b> &lt;format&gt;</dt> 
<dd>Output detailed assignment results for each read or readpair. Results are saved to a file that is in one of the following formats: CORE, SAM and BAM. See Users Guide for more info about these formats.</dd> 
<dt><b>--Rpath</b> &lt;string&gt;</dt> 
<dd>Specify a directory to save the detailed assignment results. If unspecified, the directory where counting results are saved is used.</dd>
</dl>
<p># Miscellaneous</p>
<dl> 
<dt><b>--tmpDir</b> &lt;string&gt;</dt> 
<dd>Directory under which intermediate files are saved (later removed). By default, intermediate files will be saved to the directory specified in '-o' argument.</dd> 
<dt><b>--maxMOp</b> &lt;int&gt;</dt> 
<dd>Maximum number of 'M' operations allowed in a CIGAR string. 10 by default. Both 'X' and '=' are treated as 'M' and adjacent 'M' operations are merged in the CIGAR string.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Output verbose information for debugging, such as unmatched chromosome/contig names.</dd> 
<dt><b>-v</b></dt> 
<dd>Output version of the program.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Alexandre Mestiashvili for the Debian distribution and <br/> can be used for any other usage of the program.</p>
