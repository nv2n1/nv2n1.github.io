---
title: "samtools-mpileup(1)"
name: "samtools-mpileup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-mpileup/"
description: "samtools-mpileup – produces \"pileup\" textual format from an alignment"
---

<p>samtools-mpileup – produces &quot;pileup&quot; textual format from an alignment</p> <h2>SYNOPSIS</h2>
<pre><code>samtools mpileup [-EB] [-C capQcoef] [-r reg] [-f in.fa] [-l list] [-Q minBaseQ] [-q minMapQ] in.bam [in2.bam [...]]</code></pre><h2>DESCRIPTION</h2>
<p>Generate text pileup output for one or multiple BAM files. Each input file produces a separate group of pileup columns in the output.</p>
<p>Note that there are two orthogonal ways to specify locations in the input file; via <b>-r</b> <i>region</i> and <b>-l</b> <i>file</i>. The former uses (and requires) an index to do random access while the latter streams through the file contents filtering out the specified regions, requiring no index. The two may be used in conjunction. For example a BED file containing locations of genes in chromosome 20 could be specified using <b>-r 20 -l chr20.bed</b>, meaning that the index is used to find chromosome 20 and then it is filtered for the regions listed in the bed file.</p>
<p>Unmapped reads are not considered and are always discarded. By default secondary alignments, QC failures and duplicate reads will be omitted, along with low quality bases and some reads in high depth regions. See the <b>--ff</b>, <b>-Q</b> and <b>-d</b> options for changing this.</p>
 <h3>Pileup Format</h3>
<p>Pileup format consists of TAB-separated lines, with each line representing the pileup of reads at a single genomic position.</p>
<p>Several columns contain numeric quality values encoded as individual ASCII characters. Each character can range from “!” to “~” and is decoded by taking its ASCII value and subtracting 33; e.g., “A” encodes the numeric value 32.</p>
<p>The first three columns give the position and reference:</p>
<dl> 
<dt>○</dt> 
<dd>Chromosome name.</dd> 
<dt>○</dt> 
<dd>1-based position on the chromosome.</dd> 
<dt>○</dt> 
<dd>Reference base at this position (this will be “N” on all lines if <b>-f</b>/<b>--fasta-ref</b> has not been used).</dd>
</dl>
<p>The remaining columns show the pileup data, and are repeated for each input BAM file specified:</p>
<dl> 
<dt>○</dt> 
<dd>Number of reads covering this position.</dd> 
<dt>○</dt> 
<dd>Read bases. This encodes information on matches, mismatches, indels, strand, mapping quality, and starts and ends of reads. <p>For each read covering the position, this column contains:</p> </dd>
</dl> <ul> <li>If this is the first position covered by the read, a “^” character followed by the alignment's mapping quality encoded as an ASCII character.</li> <li>A single character indicating the read base and the strand to which the read has been mapped: <table> <tr> <td style="text-align: center;">Forward</td> <td style="text-align: center;">Reverse</td> <td style="text-align: center;">Meaning</td> </tr> <tr> </tr> <tr> <td style="text-align: center;"><b>.</b> dot</td> <td style="text-align: center;"><b>,</b> comma</td> <td>Base matches the reference base</td> </tr> <tr> <td style="text-align: center;"><b>ACGTN</b></td> <td style="text-align: center;"><b>acgtn</b></td> <td>Base is a mismatch to the reference base</td> </tr> <tr> <td style="text-align: center;"><b>&gt;</b></td> <td style="text-align: center;"><b>&lt;</b></td> <td>Reference skip (due to CIGAR “N”)</td> </tr> <tr> <td style="text-align: center;"><b>*</b></td> <td style="text-align: center;"><b>*</b>/<b>#</b></td> <td>Deletion of the reference base (CIGAR “D”)</td> </tr> </table> <p>Deleted bases are shown as “*” on both strands unless <b>--reverse-del</b> is used, in which case they are shown as “#” on the reverse strand.</p> </li> <li>If there is an insertion after this read base, text matching “\+[0-9]+[ACGTNacgtn*#]+”: a “+” character followed by an integer giving the length of the insertion and then the inserted sequence. Pads are shown as “*” unless <b>--reverse-del</b> is used, in which case pads on the reverse strand will be shown as “#”.</li> <li>If there is a deletion after this read base, text matching “-[0-9]+[ACGTNacgtn]+”: a “-” character followed by the deleted reference bases represented similarly. (Subsequent pileup lines will contain “*” for this read indicating the deleted bases.)</li> <li>If this is the last position covered by the read, a “$” character.</li>
</ul> <dl> 
<dt>○</dt> 
<dd>Base qualities, encoded as ASCII characters.</dd> 
<dt>○</dt> 
<dd>Alignment mapping qualities, encoded as ASCII characters. (Column only present when <b>-s</b>/<b>--output-MQ</b> is used.)</dd> 
<dt>○</dt> 
<dd>Comma-separated 1-based positions within the alignments, in the orientation shown in the input file. E.g., 5 indicates that it is the fifth base of the corresponding read that is mapped to this genomic position. (Column only present when <b>-O</b>/<b>--output-BP</b> is used.)</dd> 
<dt>○</dt> 
<dd>Additional comma-separated read field columns, as selected via <b>--output-extra</b>. The fields selected appear in the same order as in SAM: <b>QNAME</b>, <b>FLAG</b>, <b>RNAME</b>, <b>POS</b>, <b>MAPQ</b> (displayed numerically), <b>RNEXT</b>, <b>PNEXT</b>, followed by <b>RLEN</b> for unclipped read length.</dd> 
<dt>○</dt> 
<dd>Comma-separated 1-based positions within the alignments, in 5' to 3' orientation. E.g., 5 indicates that it is the fifth base of the corresponding read as produced by the sequencing instrument, that is mapped to this genomic position. (Column only present when <b>--output-BP-5</b> is used.)  </dd> 
<dt>○</dt> 
<dd>Additional read tag field columns, as selected via <b>--output-extra</b>. These columns are formatted as determined by <b>--output-sep</b> and <b>--output-empty</b> (comma-separated by default), and appear in the same order as the tags are given in <b>--output-extra</b>. <p>Any output column that would be empty, such as a tag which is not present or the filtered sequence depth is zero, is reported as &quot;*&quot;. This ensures a consistent number of columns across all reported positions.</p>  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-6, --illumina1.3+</b></dt> 
<dd>Assume the quality is in the Illumina 1.3+ encoding.</dd> 
<dt><b>-A, --count-orphans</b></dt> 
<dd>Do not skip anomalous read pairs in variant calling. Anomalous read pairs are those marked in the FLAG field as paired in sequencing but without the properly-paired flag set.</dd> 
<dt><b>-b, --bam-list</b><i> FILE</i></dt> 
<dd>List of input BAM files, one file per line [null]</dd> 
<dt><b>-B, --no-BAQ</b></dt> 
<dd>Disable base alignment quality (BAQ) computation. See <b>BAQ</b> below.</dd> 
<dt><b>-C, --adjust-MQ</b><i> INT</i></dt> 

</dl>
<p>Coefficient for downgrading mapping quality for reads containing excessive mismatches. Mismatches are counted as a proportion of the number of aligned bases (&quot;M&quot;, &quot;X&quot; or &quot;=&quot; CIGAR operations), along with their quality, to derive an upper-bound of the mapping quality. Original mapping qualities lower than this are left intact, while higher ones are capped at the new adjusted score.</p><p>The exact formula is complex and likely tuned to specific instruments and specific alignment tools, so this option is disabled by default (indicated as having a zero value). Variables in the formulae and their meaning are defined below.</p>

<table> <tr> <td><b>Variable</b></td> <td><b>Meaning / formula</b></td> </tr> <tr> </tr> <tr> <td><b>M</b></td> <td>The number of matching CIGAR bases (operation &quot;M&quot;, &quot;X&quot; or &quot;=&quot;).</td> </tr> <tr> <td><b>X</b></td> <td>The number of substitutions with quality &gt;= 13.</td> </tr> <tr> <td><b>SubQ</b></td> <td>The summed quality of substitution bases included in X, capped at a maximum of quality 33 per mismatching base.</td> </tr> <tr> <td><b>ClipQ</b></td> <td>The summed quality of soft-clipped or hard-clipped bases. This has no minimum or maximum quality threshold per base. For hard-clipped bases the per-base quality is taken as 13.</td> </tr> <tr> </tr> <tr> <td><b>T</b></td> <td>SubQ - 10 * log10(M^X / X!) + ClipQ/5</td> </tr> <tr> <td><b>Cap</b></td> <td>MAX(0, INT * sqrt((INT - T) / INT))</td> </tr>
</table>
<p>Some notes on the impact of this.</p>

<dl> 
<dt>○</dt> 
<dd>As the number of mismatches increases, the mapping quality cap reduces, eventually resulting in discarded alignments.  </dd> 
<dt>○</dt> 
<dd>High quality mismatches reduces the cap faster than low quality mismatches.  </dd> 
<dt>○</dt> 
<dd>The starting INT value also acts as a hard cap on mapping quality, even when zero mismatches are observed.  </dd> 
<dt>○</dt> 
<dd>Indels have no impact on the mapping quality.</dd>
</dl>
<p>The intent of this option is to work around aligners that compute a mapping quality using a local alignment without having any regard to the degree of clipping required or consideration of potential contamination or large scale insertions with respect to the reference. A record may align uniquely and have no close second match, but having a high number of mismatches may still imply that the reference is not the correct site.</p>
<p>However we do not recommend use of this parameter unless you fully understand the impact of it and have determined that it is appropriate for your sequencing technology.</p> 
<dl> 
<dt><b>-d, --max-depth</b><i> INT</i></dt> 
<dd>At a position, read maximally <i>INT</i> reads per input file. Setting this limit reduces the amount of memory and time needed to process regions with very high coverage. Passing zero for this option sets it to the highest possible value, effectively removing the depth limit. [8000] <p>Note that up to release 1.8, samtools would enforce a minimum value for this option. This no longer happens and the limit is set exactly as specified.</p> </dd> 
<dt><b>-E, --redo-BAQ</b></dt> 
<dd>Recalculate BAQ on the fly, ignore existing BQ tags. See <b>BAQ</b> below.</dd> 
<dt><b>-f, --fasta-ref</b><i> FILE</i></dt> 
<dd>The <b>faidx</b>-indexed reference file in the FASTA format. The file can be optionally compressed by <b>bgzip</b>. [null] <p>Supplying a reference file will enable base alignment quality calculation for all reads aligned to a reference in the file. See <b>BAQ</b> below.</p> </dd> 
<dt><b>-G, --exclude-RG</b><i> FILE</i></dt> 
<dd>Exclude reads from read groups listed in FILE (one @RG-ID per line)</dd> 
<dt><b>-l, --positions</b><i> FILE</i></dt> 
<dd>BED or position list file containing a list of regions or sites where pileup or BCF should be generated. Position list files contain two columns (chromosome and position) and start counting from 1. BED files contain at least 3 columns (chromosome, start and end position) and are 0-based half-open. <br/> While it is possible to mix both position-list and BED coordinates in the same file, this is strongly ill advised due to the differing coordinate systems. [null]</dd> 
<dt><b>-q, --min-MQ</b><i> INT</i></dt> 
<dd>Minimum mapping quality for an alignment to be used [0]</dd> 
<dt><b>-Q, --min-BQ</b><i> INT</i></dt> 
<dd>Minimum base quality for a base to be considered. [13] <p>Note base-quality 0 is used as a filtering mechanism for overlap removal which marks bases as having quality zero and lets the base quality filter remove them. Hence using <b>--min-BQ 0</b> will make the overlapping bases reappear, albeit with quality zero.</p> </dd> 
<dt><b>-r, --region</b><i> STR</i></dt> 
<dd>Only generate pileup in region. Requires the BAM files to be indexed. If used in conjunction with -l then considers the intersection of the two requests. <i>STR</i> [all sites]</dd> 
<dt><b>-R, --ignore-RG</b></dt> 
<dd>Ignore RG tags. Treat all reads in one BAM as one sample.</dd> 
<dt><b>--rf, --incl-flags</b><i> STR|INT</i></dt> 
<dd>Required flags: only include reads with any of the mask bits set [null]. Note this is implemented as a filter-out rule, rejecting reads that have none of the mask bits set. Hence this does not override the <b>--excl-flags</b> option.</dd> 
<dt><b>--ff, --excl-flags</b><i> STR|INT</i></dt> 
<dd>Filter flags: skip reads with any of the mask bits set. This defaults to SECONDARY,QCFAIL,DUP. The option is not accumulative, so specifying e.g. <b>--ff QCFAIL</b> will reenable output of secondary and duplicate alignments. Note this does not override the <b>--incl-flags</b> option.</dd> 
<dt><b>-x, --ignore-overlaps-removal, --disable-overlap-removal</b></dt> 
<dd>Overlap detection and removal is enabled by default. This option turns it off. <p>When enabled, where the ends of a read-pair overlap the overlapping region will have one base selected and the duplicate base nullified by setting its phred score to zero. It will then be discarded by the <b>--min-BQ</b> option unless this is zero.</p> <p>The quality values of the retained base within an overlap will be the summation of the two bases if they agree, or 0.8 times the higher of the two bases if they disagree, with the base nucleotide also being the higher confident call.</p> </dd> 
<dt><b>-X</b></dt> 
<dd>Include customized index file as a part of arguments. See <b>EXAMPLES</b> section for sample of usage.  </dd>
</dl>
<p><b>Output Options:</b></p>
<dl> 
<dt><b>-o, --output </b><i>FILE</i></dt> 
<dd>Write pileup output to <i>FILE</i>, rather than the default of standard output.  </dd> 
<dt><b>-O, --output-BP</b></dt> 
<dd>Output base positions on reads in orientation listed in the SAM file (left to right).</dd> 
<dt><b>--output-BP-5</b></dt> 
<dd>Output base positions on reads in their original 5' to 3' orientation.</dd> 
<dt><b>-s, --output-MQ</b></dt> 
<dd>Output mapping qualities encoded as ASCII characters.</dd> 
<dt><b>--output-QNAME</b></dt> 
<dd>Output an extra column containing comma-separated read names. Equivalent to <b>--output-extra QNAME</b>.</dd> 
<dt><b>--output-extra</b><i> STR</i></dt> 
<dd>Output extra columns containing comma-separated values of read fields or read tags. The names of the selected fields have to be provided as they are described in the SAM Specification (pag. 6) and will be output by the mpileup command in the same order as in the document (i.e. <b>QNAME</b>, <b>FLAG</b>, <b>RNAME</b>,...) The names are case sensitive. Currently, only the following fields are supported:</dd>
<dd><b>QNAME, FLAG, RNAME, POS, MAPQ, RNEXT, PNEXT, RLEN</b></dd> 
 
<dd>Anything that is not on this list is treated as a potential tag, although only two character tags are accepted. In the mpileup output, tag columns are displayed in the order they were provided by the user in the command line. Field and tag names have to be provided in a comma-separated string to the mpileup command. Tags with type <b>B</b> (byte array) type are not supported. An absent or unsupported tag will be listed as &quot;*&quot;. E.g.</dd> 
 
<dd><b>samtools mpileup --output-extra FLAG,QNAME,RG,NM in.bam</b></dd> 
 
<dd>will display four extra columns in the mpileup output, the first being a list of comma-separated read names, followed by a list of flag values, a list of RG tag values and a list of NM tag values. Field values are always displayed before tag values.</dd></dl>
<dl> 
<dt><b>--output-sep</b><i> CHAR</i></dt> 
<dd>Specify a different separator character for tag value lists, when those values might contain one or more commas (<b>,</b>), which is the default list separator. This option only affects columns for two-letter tags like NM; standard fields like FLAG or QNAME will always be separated by commas.</dd> 
<dt><b>--output-empty</b><i> CHAR</i></dt> 
<dd>Specify a different 'no value' character for tag list entries corresponding to reads that don't have a tag requested with the <b>--output-extra</b> option. The default is <b>*</b>. <p>This option only applies to rows that have at least one read in the pileup, and only to columns for two-letter tags. Columns for empty rows will always be printed as <b>*</b>.</p>  </dd> 
<dt><b>-M, --output-mods</b></dt> 
<dd>Adds base modification markup into the sequence column. This uses the <b>Mm</b> and <b>Ml</b> auxiliary tags (or their uppercase equivalents). Any base in the sequence output may be followed by a series of <i>strand</i> <i>code</i> <i>quality</i> strings enclosed within square brackets where strand is &quot;+&quot; or &quot;-&quot;, code is a single character (such as &quot;m&quot; or &quot;h&quot;) or a ChEBI numeric in parentheses, and quality is an optional numeric quality value. For example a &quot;C&quot; base with possible 5mC and 5hmC base modification may be reported as &quot;C[+m179+h40]&quot;. <p>Quality values are from 0 to 255 inclusive, representing a linear scale of probability 0.0 to 1.0 in 1/256ths increments. If quality values are absent (no <b>Ml</b> tag) these are omitted, giving an example string of &quot;C[+m+h]&quot;.</p> <p>Note the base modifications may be identified on the reverse strand, either due to the native ability for this detection by the sequencing instrument or by the sequence subsequently being reverse complemented. This can lead to modification codes, such as &quot;m&quot; meaning 5mC, being shown for their complementary bases, such as &quot;G[-m50]&quot;.</p> <p>When <b>--output-mods</b> is selected base modifications can appear on any base in the sequence output, including during insertions. This may make parsing the string more complex, so also see the <b>--no-output-ins-mods</b> and <b>--no-output-ins</b> options to simplify this process.</p>  </dd> 
<dt><b>--no-output-ins</b></dt> 
<dd>Do not output the inserted bases in the sequence column. Usually this is reported as &quot;+<i>length</i> <i>sequence</i>&quot;, but with this option it becomes simply &quot;+<i>length</i>&quot;. For example an insertion of AGT in a pileup column changes from &quot;CCC+3AGTGCC&quot; to &quot;CCC+3GCC&quot;. <p>Specifying this option twice also removes the &quot;+<i>length</i>&quot; portion, changing the example above to &quot;CCCGCC&quot;.</p> <p>The purpose of this change is to simplify parsing using basic regular expressions, which traditionally cannot perform counting operations. It is particularly beneficial when used in conjunction with <b>--output-mods</b> as the syntax of the inserted sequence is adjusted to also report possible base modifications, but see also <b>--no-output-ins-mods</b> as an alternative.</p>  </dd> 
<dt><b>--no-output-ins-mods</b></dt> 
<dd>Outputs the inserted bases in the sequence, but excluding any base modifications. This only affects output when <b>--output-mods</b> is also used.  </dd> 
<dt><b>--no-output-del</b></dt> 
<dd>Do not output deleted reference bases in the sequence column. Normally this is reported as &quot;+<i>length</i> <i>sequence</i>&quot;, but with this option it becomes simply &quot;+<i>length</i>&quot;. For example an deletion of 3 unknown bases (due to no reference being specified) would normally be seen in a column as e.g. &quot;CCC-3NNNGCC&quot;, but will be reported as &quot;CCC-3GCC&quot; with this option. <p>Specifying this option twice also removes the &quot;-<i>length</i>&quot; portion, changing the example above to &quot;CCCGCC&quot;.</p> <p>The purpose of this change is to simplify parsing using basic regular expressions, which traditionally cannot perform counting operations. See also <b>--no-output-ins</b>.</p>  </dd> 
<dt><b>--no-output-ends</b></dt> 
<dd>Removes the “^” (with mapping quality) and “$” markup from the sequence column.  </dd> 
<dt><b>--reverse-del</b></dt> 
<dd>Mark the deletions on the reverse strand with the character <b>#</b>, instead of the usual <b>*</b>.</dd> 
<dt><b>-a</b></dt> 
<dd>Output all positions, including those with zero depth.</dd> 
<dt><b>-a -a, -aa</b></dt> 
<dd>Output absolutely all positions, including unused reference sequences. Note that when used in conjunction with a BED file the -a option may sometimes operate as if -aa was specified if the reference sequence has coverage outside of the region specified in the BED file.</dd>
</dl>
<p><b>BAQ (Base Alignment Quality)</b></p>
<p>BAQ is the Phred-scaled probability of a read base being misaligned. It greatly helps to reduce false SNPs caused by misalignments. BAQ is calculated using the probabilistic realignment method described in the paper “Improving SNP discovery by base alignment quality”, Heng Li, Bioinformatics, Volume 27, Issue 8 &lt;https://doi.org/10.1093/bioinformatics/btr076&gt;</p>
<p>BAQ is applied to modify quality values before the <b>-Q</b> filtering happens and before the choice of which sequence to retain when removing overlaps.</p>
<p>BAQ is turned on when a reference file is supplied using the <b>-f</b> option. To disable it, use the <b>-B</b> option.</p>
<p>It is possible to store precalculated BAQ values in a SAM BQ:Z tag. Samtools mpileup will use the precalculated values if it finds them. The <b>-E</b> option can be used to make it ignore the contents of the BQ:Z tag and force it to recalculate the BAQ scores by making a new alignment.</p> <h2>EXAMPLES</h2>
<p>Using range: With implicit index files in1.bam.&lt;ext&gt; and in2.sam.gz.&lt;ext&gt;,</p>

<pre>samtools mpileup in1.bam in2.sam.gz -r chr10:100000-200000
</pre><p>With explicit index files,</p>

<pre>samtools mpileup in1.bam in2.sam.gz idx/in1.csi idx/in2.csi -X -r chr10:100000-200000
</pre><p>With fofn being a file of input file names, and implicit index files present with inputs,</p>

<pre>samtools mpileup -b fofn -r chr10:100000-200000
</pre><p>Using flags: To get reads with flags READ2 or REVERSE and not having any of SECONDARY,QCFAIL,DUP,</p>

<pre>samtools mpileup --rf READ2,REVERSE in.sam
</pre><p>or</p>

<pre>samtools mpileup --rf 144 in.sam
</pre><p>To get reads with flag SECONDARY,</p>

<pre>samtools mpileup --rf SECONDARY --ff QCFAIL,DUP in.sam
</pre><p>Using all possible alignmentes: To show all possible alignments, either of below two equivalent commands may be used,</p>

<pre>samtools mpileup --count-orphans --no-BAQ --max-depth 0 --fasta-ref ref_file.fa \
--min-BQ 0 --excl-flags 0 --disable-overlap-removal in.sam
samtools mpileup -A -B -d 0 -f ref_file.fa -Q 0 --ff 0 -x in.sam
</pre> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-depth</i>(1), <i>samtools-sort</i>(1), <i><a href="/docs/linux/man/1-bcftools/">bcftools</a></i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
