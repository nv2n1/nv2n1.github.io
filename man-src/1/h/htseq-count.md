---
title: "htseq-count(1)"
name: "htseq-count"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htseq-count/"
description: "htseq-count – Count the number of reads in a SAM alignment file that map to GFF features"
---

<p>htseq-count – Count the number of reads in a SAM alignment file that map to GFF features</p>
<p>Given a file with aligned sequencing reads and a list of genomic features, a common task is to count how many reads map to each feature.</p>
<p>A feature is here an interval (i.e., a range of positions) on a chromosome or a union of such intervals.</p>
<p>In the case of RNA-Seq, the features are typically genes, where each gene is considered here as the union of all its exons. One may also consider each exon as a feature, e.g., in order to check for alternative splicing. For comparative ChIP-Seq, the features might be binding region from a pre-determined list.</p>
<p>Special care must be taken to decide how to deal with reads that overlap more than one feature. The <b>htseq-count</b> script allows one to choose between three modes. Of course, if none of these fits your needs, you can write your own script with HTSeq. See the chapter tour for a step-by-step guide on how to do so. See also the FAQ at the end, if the following explanation seems to technical.</p>
<p>The three overlap resolution modes of <b>htseq-count</b> work as follows. For each position <i>i</i> in the read, a set <i>S(i)</i> is defined as the set of all features overlapping position <i>i</i>. Then, consider the set <i>S</i>, which is (with <i>i</i> running through all position within the read or a read pair)</p> <ul> <li>the union of all the sets <i>S(i)</i> for mode <b>union</b>. This mode is recommended for most use cases.</li> <li>the intersection of all the sets <i>S(i)</i> for mode <b>intersection-strict</b>.</li> <li>the intersection of all non-empty sets <i>S(i)</i> for mode <b>intersection-nonempty</b>.</li>
</ul><p>If <i>S</i> contains precisely one feature, the read (or read pair) is counted for this feature. If it contains more than one feature, the read (or read pair) is counted as <b>ambiguous</b> (and not counted for any features), and if <b>S</b> is empty, the read (or read pair) is counted as <b>no_feature</b>.</p>
<p>The following figure illustrates the effect of these three modes: [image]</p> <h2>USAGE</h2>
<p>After you have installed HTSeq (see install), you can run <b>htseq-count</b> from the command line:</p> 
<pre>htseq-count [options] &lt;alignment_file&gt; &lt;gff_file&gt;
</pre>
<p>If the file <b>htseq-qa</b> is not in your path, you can, alternatively, call the script with</p> 
<pre>python -m HTSeq.scripts.count [options] &lt;alignment_file&gt; &lt;gff_file&gt;
</pre>
<p>The <b>&lt;alignment_file&gt;</b> contains the aligned reads in the SAM format. (Note that the <i>SAMtools</i> contain Perl scripts to convert most alignment formats to SAM.) Make sure to use a splicing-aware aligner such as TopHat. HTSeq-count makes full use of the information in the CIGAR field.</p>
<p>To read from standard input, use <b>-</b> as <b>&lt;alignment_file&gt;</b>.</p>
<p>If you have paired-end data, pay attention to the <b>-r</b> option described below.</p>
<p>The <b>&lt;gff_file&gt;</b> contains the features in the <i>GFF format</i>.</p>
<p>The script outputs a table with counts for each feature, followed by the special counters, which count reads that were not counted for any feature for various reasons. The names of the special counters all start with a double underscore, to facilitate filtering. (Note: The double unscore was absent up to version 0.5.4). The special counters are:</p> <ul> <li><b>__no_feature</b>: reads (or read pairs) which could not be assigned to any feature (set <i>S</i> as described above was empty).</li> <li><b>__ambiguous</b>: reads (or read pairs) which could have been assigned to more than one feature and hence were not counted for any of these (set <i>S</i> had more than one element).</li> <li><b>__too_low_aQual</b>: reads (or read pairs) which were skipped due to the <b>-a</b> option, see below</li> <li><b>__not_aligned</b>: reads (or read pairs) in the SAM file without alignment</li> <li><b>__alignment_not_unique</b>: reads (or read pairs) with more than one reported alignment. These reads are recognized from the <b>NH</b> optional SAM field tag. (If the aligner does not set this field, multiply aligned reads will be counted multiple times, unless they getv filtered out by due to the <b>-a</b> option.)</li>
</ul><p><i>Important:</i> The default for strandedness is <i>yes</i>. If your RNA-Seq data has not been made with a strand-specific protocol, this causes half of the reads to be lost. Hence, make sure to set the option <b>--stranded=no</b> unless you have strand-specific data!</p> <h3>Options</h3> <dl> 
<dt><b>-f &lt;format&gt;, --format=&lt;format&gt;</b></dt> 
<dd>Format of the input data. Possible values are <b>sam</b> (for text SAM files) and <b>bam</b> (for binary BAM files). Default is <b>sam</b>.</dd>
</dl><dl> 
<dt><b>-r &lt;order&gt;, --order=&lt;order&gt;</b></dt> 
<dd>For paired-end data, the alignment have to be sorted either by read name or by alignment position. If your data is not sorted, use the <b>samtools sort</b> function of <b>samtools</b> to sort it. Use this option, with <b>name</b> or <b>pos</b> for <b>&lt;order&gt;</b> to indicate how the input data has been sorted. The default is <b>name</b>. <p>If <b>name</b> is indicated, <b>htseq-count</b> expects all the alignments for the reads of a given read pair to appear in adjacent records in the input data. For <b>pos</b>, this is not expected; rather, read alignments whose mate alignment have not yet been seen are kept in a buffer in memory until the mate is found. While, strictly speaking, the latter will also work with unsorted data, sorting ensures that most alignment mates appear close to each other in the data and hence the buffer is much less likely to overflow.</p> </dd>
</dl><dl> 
<dt><b>-s &lt;yes/no/reverse&gt;, --stranded=&lt;yes/no/reverse&gt;</b></dt> 
<dd>whether the data is from a strand-specific assay (default: <b>yes</b>) <p>For <b>stranded=no</b>, a read is considered overlapping with a feature regardless of whether it is mapped to the same or the opposite strand as the feature. For <b>stranded=yes</b> and single-end reads, the read has to be mapped to the same strand as the feature. For paired-end reads, the first read has to be on the same strand and the second read on the opposite strand. For <b>stranded=reverse</b>, these rules are reversed.</p> </dd>
</dl><dl> 
<dt><b>-a &lt;minaqual&gt;, --a=&lt;minaqual&gt;</b></dt> 
<dd>skip all reads with alignment quality lower than the given minimum value (default: 10 — Note: the default used to be 0 until version 0.5.4.)</dd>
</dl><dl> 
<dt><b>-t &lt;feature type&gt;, --type=&lt;feature type&gt;</b></dt> 
<dd>feature type (3rd column in GFF file) to be used, all features of other type are ignored (default, suitable for RNA-Seq analysis using an <i>Ensembl GTF</i> file: <b>exon</b>)</dd>
</dl><dl> 
<dt><b>-i &lt;id attribute&gt;, --idattr=&lt;id attribute&gt;</b></dt> 
<dd>GFF attribute to be used as feature ID. Several GFF lines with the same feature ID will be considered as parts of the same feature. The feature ID is used to identity the counts in the output table. The default, suitable for RNA-Seq analysis using an Ensembl GTF file, is <b>gene_id</b>.</dd>
</dl><dl> 
<dt><b>-m &lt;mode&gt;, --mode=&lt;mode&gt;</b></dt> 
<dd>Mode to handle reads overlapping more than one feature. Possible values for <i>&lt;mode&gt;</i> are <b>union</b>, <b>intersection-strict</b> and <b>intersection-nonempty</b> (default: <b>union</b>)</dd>
</dl><dl> 
<dt><b>-o &lt;samout&gt;, --samout=&lt;samout&gt;</b></dt> 
<dd>write out all SAM alignment records into an output SAM file called &lt;samout&gt;, annotating each line with its assignment to a feature or a special counter (as an optional field with tag ‘XF’)</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>suppress progress report and warnings</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a usage summary and exit</dd>
</dl><h3>Frequenctly asked questions</h3> <dl> 
<dt><b><i>My shell reports “command not found” when I try to run “htseq-count”. How can I launch the script?</i></b></dt> 
<dd>The file “htseq-count” has to be in the system’s <i>search path</i>. By default, Python places it in its script directory, which you have to add to your search path. A maybe easier alternative is to write <b>python -m HTSeq.scripts.count</b> instead of <b>htseq-count</b>, followed by the options and arguments, which will launch the htseq-count script as well.</dd>
</dl><dl> 
<dt><b><i>Why are multi-mapping reads and reads overlapping multiple features discarded rather than counted for each feature?</i></b></dt> 
<dd>The primary intended use case for <b>htseq-count</b> is <i>differential</i> expression analysis, where one compares the expression of the same gene across samples and not the expression of different genes within a sample. Now, consider two genes, which share a stretch of common sequence such that for a read mapping to this stretch, the aligner cannot decide which of the two genes the read originated from and hence reports a multiple alignment. If we discard all such reads, we undercount the total output of the genes, but the <i>ratio</i> of expression strength (the “fold change”) between samples or experimental condition will still be correct, because we discard the same fratcion of reads in all samples. On the other hand, if we counted these reads for both genes, a subsequent diffential-expression analysis might find false positives: Even if only one of the gene changes increases its expression in reaction to treatment, the additional read caused by this would be counted for both genes, giving the wrong appearance that both genes reacted to the treatment.</dd> 
<dt><b><i>I have used a GTF file generated by the Table Browser function of the UCSC Genome Browser, and most reads are counted as ambiguous. Why?</i></b></dt> 
<dd>In these files, the <b>gene_id</b> attribute incorrectly contains the same value as the <b>transcript_id</b> attribute and hence a different value for each transcript of the same gene. Hence, if a read maps to an exon shared by several transcripts of the same gene, this will appear to <b>htseq-count</b> as and overlap with several genes. Therefore, these GTF files cannot be used as is. Either correct the incorrect <b>gene_id</b> attributes with a suitable script, or use a GTF file from a different source.</dd> 
<dt><b><i>Can I use htseq-count to count reads mapping to transcripts rather than genes?</i></b></dt> 
<dd>In principle, you could instruct htseq-count to count for each of a gene’s transcript individually, by specifying <b>--idattr transcript_id</b>. However, all reads mapping to exons shared by several transcripts will then be considered ambiguous. (See second question.) Counting them for each transcript that contains the exons would be possible but makes little sense for typical use cases. (See first question.) If you want to perform differential expression analysis on the level of individual transcripts, maybe ahve a look at <i>our paper on DEXSeq</i> for a discussion on why we prefer performing such analyses on the level of exons instead.</dd>
</dl><dl> 
<dt><b><i>For paired-end data, does htseq-count count reads or read pairs?</i></b></dt> 
<dd>Read pairs. The script is designed to count “units of evidence” for gene expression. If both mates map to the same gene, this still only shows that one cDNA fragment originated from that gene. Hence, it should be counted only once.</dd> 
<dt><b><i>What happens if the two reads in a pair overlap two different features?</i></b></dt> 
<dd>The same as if one read overlaps two features: The read or read pair is counted as ambiguous.</dd> 
<dt><b><i>What happened if the mate of an aligned read is not aligned?</i></b></dt> 
<dd>For the default mode “union”, only the aligned read determines how the read pair is counted. For the other modes, see their description.</dd> 
<dt><b><i>Most of my RNA-Seq reads are counted as ``__no_feature``. What could have gone wrong?</i></b></dt> 
<dd>Common causes include: - The <b>--stranded</b> option was set wrongly. Use a genome browser (e.g., IGV) to check. - The GTF file uses coordinates from another reference assembly as the SAM file. - The chromosome names differ between GTF and SAM file (e.g., <b>chr1</b> in one file and jsut <b>1</b> in the other).</dd> 
<dt><b><i>Which overlap mode should I use?</i></b></dt> 
<dd>When I wrote <b>htseq-count</b>, I was not sure which option is best and included three possibilities. Now, several years later, I have seen very few cases where the default <b>union</b> would not be appropriate and hence tend to recommend to just stick to <b>union</b>.</dd> 
<dt><b><i>I have a GTF file? How do I convert it to GFF?</i></b></dt> 
<dd>No need to do that, because GTF is a tightening of the GFF format. Hence, all GTF files are GFF files, too. By default, htseq-count expects a GTF file.</dd> 
<dt><b><i>I have a GFF file, not a GTF file. How can I use it to count RNA-Seq reads?</i></b></dt> 
<dd>The GTF format specifies, inter alia, that exons are marked by the word <b>exon</b> in the third column and that the gene ID is given in an attribute named <b>gene_id</b>, and htseq-count expects these words to be used by default. If you GFF file uses a word other than <b>exon</b> in its third column to mark lines describing exons, notify <b>htseq-count</b> using the <b>--type</b> option. If the name of the attribute containing the gene ID for exon lines is not <b>gene_id</b>, use the <b>--idattr</b>. Often, its is, for example, <b>Parent</b>, <b>GeneID</b> or <b>ID</b>. Make sure it is the gene ID and not the exon ID.</dd> 
<dt><b><i>How can I count overlaps with features other than genes/exons?</i></b></dt> 
<dd>If you have GFF file listing your features, use it together with the <b>--type</b> and <b>--idattr</b> options. If your feature intervals need to be computed, you are probably better off writing your own counting script (provided you have some knowledge of Python). Follow the tutorial in the other pages of this documentation to see how to use HTSeq for this.</dd> 
<dt><b><i>How should I cite htseq-count in a publication?</i></b></dt> 
<dd>Please cite HTSeq as follows: S Anders, T P Pyl, W Huber: <i>HTSeq — A Python framework to work with</i> <i>high-throughput sequencing data</i>. bioRxiv 2014. <i>doi: 10.1101/002824</i>. (This is a preprint currently under review. We will replace this with the reference to the final published version once available.)</dd>
</dl><h2>AUTHOR</h2>
<p>Simon Anders</p> <h2>COPYRIGHT</h2>
<p>2017, Simon Anders</p>
