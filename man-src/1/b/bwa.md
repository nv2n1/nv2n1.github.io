---

title: "bwa(1)"
name: "bwa"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bwa/"
description: "bwa – Burrows-Wheeler Alignment Tool"
---

<p>bwa – Burrows-Wheeler Alignment Tool</p> <h2>SYNOPSIS</h2>
<p>bwa index ref.fa</p><p>bwa mem ref.fa reads.fq &gt; aln-se.sam</p><p>bwa mem ref.fa read1.fq read2.fq &gt; aln-pe.sam</p><p>bwa aln ref.fa short_read.fq &gt; aln_sa.sai</p><p>bwa samse ref.fa aln_sa.sai short_read.fq &gt; aln-se.sam</p><p>bwa sampe ref.fa aln_sa1.sai aln_sa2.sai read1.fq read2.fq &gt; aln-pe.sam</p><p>bwa bwasw ref.fa long_read.fq &gt; aln.sam</p><h2>DESCRIPTION</h2>
<p>BWA is a software package for mapping low-divergent sequences against a large reference genome, such as the human genome. It consists of three algorithms: BWA-backtrack, BWA-SW and BWA-MEM. The first algorithm is designed for Illumina sequence reads up to 100bp, while the rest two for longer sequences ranged from 70bp to 1Mbp. BWA-MEM and BWA-SW share similar features such as long-read support and split alignment, but BWA-MEM, which is the latest, is generally recommended for high-quality queries as it is faster and more accurate. BWA-MEM also has better performance than BWA-backtrack for 70-100bp Illumina reads.</p>
<p>For all the algorithms, BWA first needs to construct the FM-index for the reference genome (the <b>index</b> command). Alignment algorithms are invoked with different sub-commands: <b>aln</b>/<b>samse</b>/<b>sampe</b> for BWA-backtrack, <b>bwasw</b> for BWA-SW and <b>mem</b> for the BWA-MEM algorithm.</p>
 <h2>COMMANDS AND OPTIONS</h2>
<dl> 
<dt><b>index</b></dt> 
<dd><b>bwa index</b> [<b>-p</b> <i>prefix</i>] [<b>-a</b> <i>algoType</i>] <i>db.fa</i> <p>Index database sequences in the FASTA format.</p> <p><b>OPTIONS:</b></p> </dd>
</dl> <dl> 
<dt><b>-p</b><i> STR</i></dt> 
<dd>Prefix of the output database [same as db filename]</dd> 
<dt><b>-a</b><i> STR</i></dt> 
<dd>Algorithm for constructing BWT index. BWA implements three algorithms for BWT construction: <b>is</b>, <b>bwtsw</b> and <b>rb2</b>. The first algorithm is a little faster for small database but requires large RAM and does not work for databases with total length longer than 2GB. The second algorithm is adapted from the BWT-SW source code. It in theory works with database with trillions of bases. When this option is not specified, the appropriate algorithm will be chosen automatically.</dd>
</dl> 
<dl> 
<dt><b>mem</b></dt> 
<dd><b>bwa mem</b> [<b>-aCHjMpP</b>] [<b>-t</b> <i>nThreads</i>] [<b>-k</b> <i>minSeedLen</i>] [<b>-w</b> <i>bandWidth</i>] [<b>-d</b> <i>zDropoff</i>] [<b>-r</b> <i>seedSplitRatio</i>] [<b>-c</b> <i>maxOcc</i>] [<b>-D</b> <i>chainShadow</i>] [<b>-m</b> <i>maxMateSW</i>] [<b>-W</b> <i>minSeedMatch</i>] [<b>-A</b> <i>matchScore</i>] [<b>-B</b> <i>mmPenalty</i>] [<b>-O</b> <i>gapOpenPen</i>] [<b>-E</b> <i>gapExtPen</i>] [<b>-L</b> <i>clipPen</i>] [<b>-U</b> <i>unpairPen</i>] [<b>-x</b> <i>readType</i>] [<b>-R</b> <i>RGline</i>] [<b>-H</b> <i>HDlines</i>] [<b>-v</b> <i>verboseLevel</i>] <i>db.prefix</i> <i>reads.fq</i> [<i>mates.fq</i>] <p>Align 70bp-1Mbp query sequences with the BWA-MEM algorithm. Briefly, the algorithm works by seeding alignments with maximal exact matches (MEMs) and then extending seeds with the affine-gap Smith-Waterman algorithm (SW).</p> <p>If <i>mates.fq</i> file is absent and option <b>-p</b> is not set, this command regards input reads are single-end. If <i>mates.fq</i> is present, this command assumes the <i>i</i>-th read in <i>reads.fq</i> and the <i>i</i>-th read in <i>mates.fq</i> constitute a read pair. If <b>-p</b> is used, the command assumes the 2<i>i</i>-th and the (2<i>i</i>+1)-th read in <i>reads.fq</i> constitute a read pair (such input file is said to be interleaved). In this case, <i>mates.fq</i> is ignored. In the paired-end mode, the <b>mem</b> command will infer the read orientation and the insert size distribution from a batch of reads.</p> <p>The BWA-MEM algorithm performs local alignment. It may produce multiple primary alignments for different part of a query sequence. This is a crucial feature for long sequences. However, some tools may not work with split alignments. One may consider to use option <b>-M</b> to flag shorter split hits as secondary.</p>  </dd>
</dl> <dl> 
<dt><b>ALGORITHM OPTIONS:</b></dt> 
 
<dt><b>-t</b><i> INT</i></dt> 
<dd>Number of threads [1]</dd> 
<dt><b>-k</b><i> INT</i></dt> 
<dd>Minimum seed length. Matches shorter than <i>INT</i> will be missed. The alignment speed is usually insensitive to this value unless it significantly deviates from 20. [19]</dd> 
<dt><b>-w</b><i> INT</i></dt> 
<dd>Band width. Essentially, gaps longer than <i>INT</i> will not be found. Note that the maximum gap length is also affected by the scoring matrix and the hit length, not solely determined by this option. [100]</dd> 
<dt><b>-d</b><i> INT</i></dt> 
<dd>Off-diagonal X-dropoff (Z-dropoff). Stop extension when the difference between the best and the current extension score is above |<i>i</i>-<i>j</i>|*<i>A</i>+<i>INT</i>, where <i>i</i> and <i>j</i> are the current positions of the query and reference, respectively, and <i>A</i> is the matching score. Z-dropoff is similar to BLAST's X-dropoff except that it doesn't penalize gaps in one of the sequences in the alignment. Z-dropoff not only avoids unnecessary extension, but also reduces poor alignments inside a long good alignment. [100]</dd> 
<dt><b>-r</b><i> FLOAT</i></dt> 
<dd>Trigger re-seeding for a MEM longer than <i>minSeedLen</i>*<i>FLOAT</i>. This is a key heuristic parameter for tuning the performance. Larger value yields fewer seeds, which leads to faster alignment speed but lower accuracy. [1.5]</dd> 
<dt><b>-c</b><i> INT</i></dt> 
<dd>Discard a MEM if it has more than <i>INT</i> occurrence in the genome. This is an insensitive parameter. [500]</dd> 
<dt><b>-D</b><i> FLOAT</i></dt> 
<dd>Drop chains shorter than <i>FLOAT</i> fraction of the longest overlapping chain [0.5]</dd> 
<dt><b>-m</b><i> INT</i></dt> 
<dd>Perform at most <i>INT</i> rounds of mate-SW [50]</dd> 
<dt><b>-W</b><i> INT</i></dt> 
<dd>Drop a chain if the number of bases in seeds is smaller than <i>INT</i>. This option is primarily used for longer contigs/reads. When positive, it also affects seed filtering. [0]</dd> 
<dt><b>-P</b></dt> 
<dd>In the paired-end mode, perform SW to rescue missing hits only but do not try to find hits that fit a proper pair.  </dd> 
<dt><b>SCORING OPTIONS:</b></dt> 
 
<dt><b>-A</b><i> INT</i></dt> 
<dd>Matching score. [1]</dd> 
<dt><b>-B</b><i> INT</i></dt> 
<dd>Mismatch penalty. The sequence error rate is approximately: {.75 * exp[-log(4) * B/A]}. [4]</dd> 
<dt><b>-O</b><i> INT[,INT]</i></dt> 
<dd>Gap open penalty. If two numbers are specified, the first is the penalty of opening a deletion and the second for opening an insertion. [6]</dd> 
<dt><b>-E</b><i> INT[,INT]</i></dt> 
<dd>Gap extension penalty. If two numbers are specified, the first is the penalty of extending a deletion and second for extending an insertion. A gap of length k costs O + k*E (i.e. <b>-O</b> is for opening a zero-length gap). [1]</dd> 
<dt><b>-L</b><i> INT[,INT]</i></dt> 
<dd>Clipping penalty. When performing SW extension, BWA-MEM keeps track of the best score reaching the end of query. If this score is larger than the best SW score minus the clipping penalty, clipping will not be applied. Note that in this case, the SAM AS tag reports the best SW score; clipping penalty is not deduced. If two numbers are provided, the first is for 5'-end clipping and second for 3'-end clipping. [5]</dd> 
<dt><b>-U</b><i> INT</i></dt> 
<dd>Penalty for an unpaired read pair. BWA-MEM scores an unpaired read pair as scoreRead1+scoreRead2-<i>INT</i> and scores a paired as scoreRead1+scoreRead2-insertPenalty. It compares these two scores to determine whether we should force pairing. A larger value leads to more aggressive read pair. [17]</dd> 
<dt><b>-x</b><i> STR</i></dt> 
<dd>Read type. Changes multiple parameters unless overridden [null]</dd>
</dl> <dl> 
<dt><b>pacbio</b>:</dt> 
<dd><b>-k17 -W40 -r10 -A1 -B1 -O1 -E1 -L0</b> (PacBio reads to ref)</dd> 
<dt><b>ont2d</b>:</dt> 
<dd><b>-k14 -W20 -r10 -A1 -B1 -O1 -E1 -L0</b> (Oxford Nanopore 2D-reads to ref)</dd> 
<dt><b>intractg</b>:</dt> 
<dd><b>-B9 -O16 -L5</b> (intra-species contigs to ref)</dd>
</dl> <dl> 
<dt><b>INPUT/OUTPUT OPTIONS:</b></dt> 
 
<dt><b>-p</b></dt> 
<dd>Smart pairing. If two adjacent reads have the same name, they are considered to form a read pair. This way, paired-end and single-end reads can be mixed in a single FASTA/Q stream.</dd> 
<dt><b>-R</b><i> STR</i></dt> 
<dd>Complete read group header line. '\t' can be used in <i>STR</i> and will be converted to a TAB in the output SAM. The read group ID will be attached to every read in the output. An example is '@RG\tID:foo\tSM:bar'. [null]</dd> 
<dt><b>-H</b><i> ARG</i></dt> 
<dd>If ARG starts with @, it is interpreted as a string and gets inserted into the output SAM header; otherwise, ARG is interpreted as a file with all lines starting with @ in the file inserted into the SAM header. [null]</dd> 
<dt><b>-o</b><i> FILE</i></dt> 
<dd>Write the output SAM file to <i>FILE</i>. For compatibility with other BWA commands, this option may also be given as <b>-f</b> <i>FILE</i>. [standard output]</dd> 
<dt><b>-q</b></dt> 
<dd>Don't reduce the mapping quality of split alignment of lower alignment score.</dd> 
<dt><b>-5</b></dt> 
<dd>For split alignment, mark the segment with the smallest coordinate as the primary. It automatically applies option <b>-q</b> as well. This option may help some Hi-C pipelines. By default, BWA-MEM marks highest scoring segment as primary.</dd> 
<dt><b>-K  INT</b></dt> 
<dd>Process <i>INT</i> input bases in each batch regardless of the number of threads in use [10000000*<i>nThreads</i>]. By default, the batch size is proportional to the number of threads in use. Because the inferred insert size distribution slightly depends on the batch size, using different number of threads may produce different output. Specifying this option helps reproducibility.</dd> 
<dt><b>-T</b><i> INT</i></dt> 
<dd>Don't output alignment with score lower than <i>INT</i>. This option affects output and occasionally SAM flag 2. [30]</dd> 
<dt><b>-j</b></dt> 
<dd>Treat ALT contigs as part of the primary assembly (i.e. ignore the <i>db.prefix.alt</i> file).</dd> 
<dt><b>-h</b><i> INT[,INT2]</i></dt> 
<dd>If a query has not more than <i>INT</i> hits with score higher than 80% of the best hit, output them all in the XA tag. If <i>INT2</i> is specified, BWA-MEM outputs up to <i>INT2</i> hits if the list contains a hit to an ALT contig. [5,200]</dd> 
<dt><b>-a</b></dt> 
<dd>Output all found alignments for single-end or unpaired paired-end reads. These alignments will be flagged as secondary alignments.</dd> 
<dt><b>-C</b></dt> 
<dd>Append FASTA/Q comment to SAM output. This option can be used to transfer read meta information (e.g. barcode) to the SAM output. Note that the FASTA/Q comment (the string after a space in the header line) must conform the SAM spec (e.g. BC:Z:CGTAC). Malformed comments lead to incorrect SAM output.</dd> 
<dt><b>-Y</b></dt> 
<dd>Use soft clipping CIGAR operation for supplementary alignments. By default, BWA-MEM uses soft clipping for the primary alignment and hard clipping for supplementary alignments.</dd> 
<dt><b>-M</b></dt> 
<dd>Mark shorter split hits as secondary</dd> 
<dt><b>-v</b><i> INT</i></dt> 
<dd>Control the verbosity level of the output. This option has not been fully supported throughout BWA. Ideally, a value 0 for disabling all the output to stderr; 1 for outputting errors only; 2 for warnings and errors; 3 for all normal messages; 4 or higher for debugging. When this option takes value 4, the output is not SAM. [3]</dd> 
<dt><b>-I</b><i> FLOAT[,FLOAT[,INT[,INT]]]</i></dt> 
<dd>Specify the mean, standard deviation (10% of the mean if absent), max (4 sigma from the mean if absent) and min (4 sigma if absent) of the insert size distribution. Only applicable to the FR orientation. By default, BWA-MEM infers these numbers and the pair orientations given enough reads. [inferred]  </dd>
</dl> 
<dl> 
<dt><b>aln</b></dt> 
<dd>bwa aln [-n maxDiff] [-o maxGapO] [-e maxGapE] [-d nDelTail] [-i nIndelEnd] [-k maxSeedDiff] [-l seedLen] [-t nThrds] [-cRN] [-M misMsc] [-O gapOsc] [-E gapEsc] [-q trimQual] &lt;in.db.fasta&gt; &lt;in.query.fq&gt; &gt; &lt;out.sai&gt; <p>Find the SA coordinates of the input reads. Maximum <i>maxSeedDiff</i> differences are allowed in the first <i>seedLen</i> subsequence and maximum <i>maxDiff</i> differences are allowed in the whole sequence.</p> <p><b>OPTIONS:</b></p> </dd>
</dl> <dl> 
<dt><b>-n</b><i> NUM</i></dt> 
<dd>Maximum edit distance if the value is INT, or the fraction of missing alignments given 2% uniform base error rate if FLOAT. In the latter case, the maximum edit distance is automatically chosen for different read lengths. [0.04]</dd> 
<dt><b>-o</b><i> INT</i></dt> 
<dd>Maximum number of gap opens [1]</dd> 
<dt><b>-e</b><i> INT</i></dt> 
<dd>Maximum number of gap extensions, -1 for k-difference mode (disallowing long gaps) [-1]</dd> 
<dt><b>-d</b><i> INT</i></dt> 
<dd>Disallow a long deletion within INT bp towards the 3'-end [16]</dd> 
<dt><b>-i</b><i> INT</i></dt> 
<dd>Disallow an indel within INT bp towards the ends [5]</dd> 
<dt><b>-l</b><i> INT</i></dt> 
<dd>Take the first INT subsequence as seed. If INT is larger than the query sequence, seeding will be disabled. For long reads, this option is typically ranged from 25 to 35 for `-k 2'. [inf]</dd> 
<dt><b>-k</b><i> INT</i></dt> 
<dd>Maximum edit distance in the seed [2]</dd> 
<dt><b>-t</b><i> INT</i></dt> 
<dd>Number of threads (multi-threading mode) [1]</dd> 
<dt><b>-M</b><i> INT</i></dt> 
<dd>Mismatch penalty. BWA will not search for suboptimal hits with a score lower than (bestScore-misMsc). [3]</dd> 
<dt><b>-O</b><i> INT</i></dt> 
<dd>Gap open penalty [11]</dd> 
<dt><b>-E</b><i> INT</i></dt> 
<dd>Gap extension penalty [4]</dd> 
<dt><b>-R</b><i> INT</i></dt> 
<dd>Proceed with suboptimal alignments if there are no more than INT equally best hits. This option only affects paired-end mapping. Increasing this threshold helps to improve the pairing accuracy at the cost of speed, especially for short reads (~32bp).</dd> 
<dt><b>-c</b></dt> 
<dd>Reverse query but not complement it, which is required for alignment in the color space. (Disabled since 0.6.x)</dd> 
<dt><b>-N</b></dt> 
<dd>Disable iterative search. All hits with no more than <i>maxDiff</i> differences will be found. This mode is much slower than the default.</dd> 
<dt><b>-q</b><i> INT</i></dt> 
<dd>Parameter for read trimming. BWA trims a read down to argmax_x{\sum_{i=x+1}^l(INT-q_i)} if q_l&lt;INT where l is the original read length. [0]</dd> 
<dt><b>-I</b></dt> 
<dd>The input is in the Illumina 1.3+ read format (quality equals ASCII-64).</dd> 
<dt><b>-B</b><i> INT</i></dt> 
<dd>Length of barcode starting from the 5'-end. When <i>INT</i> is positive, the barcode of each read will be trimmed before mapping and will be written at the <b>BC</b> SAM tag. For paired-end reads, the barcode from both ends are concatenated. [0]</dd> 
<dt><b>-b</b></dt> 
<dd>Specify the input read sequence file is the BAM format. For paired-end data, two ends in a pair must be grouped together and options <b>-1</b> or <b>-2</b> are usually applied to specify which end should be mapped. Typical command lines for mapping pair-end data in the BAM format are: <p> <br/> bwa aln ref.fa -b1 reads.bam &gt; 1.sai <br/> bwa aln ref.fa -b2 reads.bam &gt; 2.sai <br/> bwa sampe ref.fa 1.sai 2.sai reads.bam reads.bam &gt; aln.sam</p> </dd> 
<dt><b>-0</b></dt> 
<dd>When <b>-b</b> is specified, only use single-end reads in mapping.</dd> 
<dt><b>-1</b></dt> 
<dd>When <b>-b</b> is specified, only use the first read in a read pair in mapping (skip single-end reads and the second reads).</dd> 
<dt><b>-2</b></dt> 
<dd>When <b>-b</b> is specified, only use the second read in a read pair in mapping.</dd>
</dl> 
<dl> 
<dt><b>samse</b></dt> 
<dd>bwa samse [-n maxOcc] &lt;in.db.fasta&gt; &lt;in.sai&gt; &lt;in.fq&gt; &gt; &lt;out.sam&gt; <p>Generate alignments in the SAM format given single-end reads. Repetitive hits will be randomly chosen.</p> <p><b>OPTIONS:</b></p> </dd>
</dl> <dl> 
<dt><b>-n</b><i> INT</i></dt> 
<dd>Maximum number of alignments to output in the XA tag for reads paired properly. If a read has more than INT hits, the XA tag will not be written. [3]</dd> 
<dt><b>-r</b><i> STR</i></dt> 
<dd>Specify the read group in a format like `@RG\tID:foo\tSM:bar'. [null]</dd>
</dl> 
<dl> 
<dt><b>sampe</b></dt> 
<dd>bwa sampe [-a maxInsSize] [-o maxOcc] [-n maxHitPaired] [-N maxHitDis] [-P] &lt;in.db.fasta&gt; &lt;in1.sai&gt; &lt;in2.sai&gt; &lt;in1.fq&gt; &lt;in2.fq&gt; &gt; &lt;out.sam&gt; <p>Generate alignments in the SAM format given paired-end reads. Repetitive read pairs will be placed randomly.</p> <p><b>OPTIONS:</b></p> </dd>
</dl> <dl> 
<dt><b>-a</b><i> INT</i></dt> 
<dd>Maximum insert size for a read pair to be considered being mapped properly. Since 0.4.5, this option is only used when there are not enough good alignment to infer the distribution of insert sizes. [500]</dd> 
<dt><b>-o</b><i> INT</i></dt> 
<dd>Maximum occurrences of a read for pairing. A read with more occurrneces will be treated as a single-end read. Reducing this parameter helps faster pairing. [100000]</dd> 
<dt><b>-P</b></dt> 
<dd>Load the entire FM-index into memory to reduce disk operations (base-space reads only). With this option, at least 1.25N bytes of memory are required, where N is the length of the genome.</dd> 
<dt><b>-n</b><i> INT</i></dt> 
<dd>Maximum number of alignments to output in the XA tag for reads paired properly. If a read has more than INT hits, the XA tag will not be written. [3]</dd> 
<dt><b>-N</b><i> INT</i></dt> 
<dd>Maximum number of alignments to output in the XA tag for disconcordant read pairs (excluding singletons). If a read has more than INT hits, the XA tag will not be written. [10]</dd> 
<dt><b>-r</b><i> STR</i></dt> 
<dd>Specify the read group in a format like `@RG\tID:foo\tSM:bar'. [null]</dd>
</dl> 
<dl> 
<dt><b>bwasw</b></dt> 
<dd>bwa bwasw [-a matchScore] [-b mmPen] [-q gapOpenPen] [-r gapExtPen] [-t nThreads] [-w bandWidth] [-T thres] [-s hspIntv] [-z zBest] [-N nHspRev] [-c thresCoef] &lt;in.db.fasta&gt; &lt;in.fq&gt; [mate.fq] <p>Align query sequences in the <i>in.fq</i> file. When <i>mate.fq</i> is present, perform paired-end alignment. The paired-end mode only works for reads Illumina short-insert libraries. In the paired-end mode, BWA-SW may still output split alignments but they are all marked as not properly paired; the mate positions will not be written if the mate has multiple local hits.</p> <p><b>OPTIONS:</b></p> </dd>
</dl> <dl> 
<dt><b>-a</b><i> INT</i></dt> 
<dd>Score of a match [1]</dd> 
<dt><b>-b</b><i> INT</i></dt> 
<dd>Mismatch penalty [3]</dd> 
<dt><b>-q</b><i> INT</i></dt> 
<dd>Gap open penalty [5]</dd> 
<dt><b>-r</b><i> INT</i></dt> 
<dd>Gap extension penalty. The penalty for a contiguous gap of size k is q+k*r. [2]</dd> 
<dt><b>-t</b><i> INT</i></dt> 
<dd>Number of threads in the multi-threading mode [1]</dd> 
<dt><b>-w</b><i> INT</i></dt> 
<dd>Band width in the banded alignment [33]</dd> 
<dt><b>-T</b><i> INT</i></dt> 
<dd>Minimum score threshold divided by a [37]</dd> 
<dt><b>-c</b><i> FLOAT</i></dt> 
<dd>Coefficient for threshold adjustment according to query length. Given an l-long query, the threshold for a hit to be retained is a*max{T,c*log(l)}. [5.5]</dd> 
<dt><b>-z</b><i> INT</i></dt> 
<dd>Z-best heuristics. Higher -z increases accuracy at the cost of speed. [1]</dd> 
<dt><b>-s</b><i> INT</i></dt> 
<dd>Maximum SA interval size for initiating a seed. Higher -s increases accuracy at the cost of speed. [3]</dd> 
<dt><b>-N</b><i> INT</i></dt> 
<dd>Minimum number of seeds supporting the resultant alignment to skip reverse alignment. [5]</dd>
</dl>  <h2>SAM ALIGNMENT FORMAT</h2>
<p>The output of the <b>`aln'</b> command is binary and designed for BWA use only. BWA outputs the final alignment in the SAM (Sequence Alignment/Map) format. Each line consists of:</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Col</b></td> <td style="text-align: center; border-right-style: solid;"><b>Field</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">1</td> <td style="border-right-style: solid;">QNAME</td> <td>Query (pair) NAME</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">2</td> <td style="border-right-style: solid;">FLAG</td> <td>bitwise FLAG</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">3</td> <td style="border-right-style: solid;">RNAME</td> <td>Reference sequence NAME</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">4</td> <td style="border-right-style: solid;">POS</td> <td>1-based leftmost POSition/coordinate of clipped sequence</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">5</td> <td style="border-right-style: solid;">MAPQ</td> <td>MAPping Quality (Phred-scaled)</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">6</td> <td style="border-right-style: solid;">CIAGR</td> <td>extended CIGAR string</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">7</td> <td style="border-right-style: solid;">MRNM</td> <td>Mate Reference sequence NaMe (`=' if same as RNAME)</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">8</td> <td style="border-right-style: solid;">MPOS</td> <td>1-based Mate POSistion</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">9</td> <td style="border-right-style: solid;">ISIZE</td> <td>Inferred insert SIZE</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">10</td> <td style="border-right-style: solid;">SEQ</td> <td>query SEQuence on the same strand as the reference</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">11</td> <td style="border-right-style: solid;">QUAL</td> <td>query QUALity (ASCII-33 gives the Phred base quality)</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">12</td> <td style="border-right-style: solid;">OPT</td> <td>variable OPTional fields in the format TAG:VTYPE:VALUE</td> </tr>
</table>

<p>Each bit in the FLAG field is defined as:</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Chr</b></td> <td style="text-align: center; border-right-style: solid;"><b>Flag</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">p</td> <td style="border-right-style: solid;">0x0001</td> <td>the read is paired in sequencing</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">P</td> <td style="border-right-style: solid;">0x0002</td> <td>the read is mapped in a proper pair</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">u</td> <td style="border-right-style: solid;">0x0004</td> <td>the query sequence itself is unmapped</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">U</td> <td style="border-right-style: solid;">0x0008</td> <td>the mate is unmapped</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">r</td> <td style="border-right-style: solid;">0x0010</td> <td>strand of the query (1 for reverse)</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">R</td> <td style="border-right-style: solid;">0x0020</td> <td>strand of the mate</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">1</td> <td style="border-right-style: solid;">0x0040</td> <td>the read is the first read in a pair</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">2</td> <td style="border-right-style: solid;">0x0080</td> <td>the read is the second read in a pair</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">s</td> <td style="border-right-style: solid;">0x0100</td> <td>the alignment is not primary</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">f</td> <td style="border-right-style: solid;">0x0200</td> <td>QC failure</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">d</td> <td style="border-right-style: solid;">0x0400</td> <td>optical or PCR duplicate</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;">S</td> <td style="border-right-style: solid;">0x0800</td> <td>supplementary alignment</td> </tr>
</table>

<p>The Please check &lt;http://samtools.sourceforge.net&gt; for the format specification and the tools for post-processing the alignment.</p>
<p>BWA generates the following optional fields. Tags starting with `X' are specific to BWA.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Tag</b></td> <td style="text-align: center;"><b>Meaning</b></td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>NM</b></td> <td>Edit distance</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>MD</b></td> <td>Mismatching positions/bases</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>AS</b></td> <td>Alignment score</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>BC</b></td> <td>Barcode sequence</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>SA</b></td> <td>Supplementary alignments</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>X0</b></td> <td>Number of best hits</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>X1</b></td> <td>Number of suboptimal hits found by BWA</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>XN</b></td> <td>Number of ambiguous bases in the referenece</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>XM</b></td> <td>Number of mismatches in the alignment</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>XO</b></td> <td>Number of gap opens</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>XG</b></td> <td>Number of gap extensions</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>XT</b></td> <td>Type: Unique/Repeat/N/Mate-sw</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>XA</b></td> <td>Alternative hits; format: /(chr,pos,CIGAR,NM;)*/</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>XS</b></td> <td>Suboptimal alignment score</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>XF</b></td> <td>Support from forward/reverse alignment</td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>XE</b></td> <td>Number of supporting seeds</td> </tr>
</table>

<p>Note that XO and XG are generated by BWT search while the CIGAR string by Smith-Waterman alignment. These two tags may be inconsistent with the CIGAR string. This is not a bug.</p>
 <h2>NOTES ON SHORT-READ ALIGNMENT</h2> <h3>Alignment Accuracy</h3>
<p>When seeding is disabled, BWA guarantees to find an alignment containing maximum <i>maxDiff</i> differences including <i>maxGapO</i> gap opens which do not occur within <i>nIndelEnd</i> bp towards either end of the query. Longer gaps may be found if <i>maxGapE</i> is positive, but it is not guaranteed to find all hits. When seeding is enabled, BWA further requires that the first <i>seedLen</i> subsequence contains no more than <i>maxSeedDiff</i> differences.</p>
<p>When gapped alignment is disabled, BWA is expected to generate the same alignment as Eland version 1, the Illumina alignment program. However, as BWA change `N' in the database sequence to random nucleotides, hits to these random sequences will also be counted. As a consequence, BWA may mark a unique hit as a repeat, if the random sequences happen to be identical to the sequences which should be unqiue in the database.</p>
<p>By default, if the best hit is not highly repetitive (controlled by -R), BWA also finds all hits contains one more mismatch; otherwise, BWA finds all equally best hits only. Base quality is NOT considered in evaluating hits. In the paired-end mode, BWA pairs all hits it found. It further performs Smith-Waterman alignment for unmapped reads to rescue reads with a high erro rate, and for high-quality anomalous pairs to fix potential alignment errors.</p>
 <h3>Estimating Insert Size Distribution</h3>
<p>BWA estimates the insert size distribution per 256*1024 read pairs. It first collects pairs of reads with both ends mapped with a single-end quality 20 or higher and then calculates median (Q2), lower and higher quartile (Q1 and Q3). It estimates the mean and the variance of the insert size distribution from pairs whose insert sizes are within interval [Q1-2(Q3-Q1), Q3+2(Q3-Q1)]. The maximum distance x for a pair considered to be properly paired (SAM flag 0x2) is calculated by solving equation Phi((x-mu)/sigma)=x/L*p0, where mu is the mean, sigma is the standard error of the insert size distribution, L is the length of the genome, p0 is prior of anomalous pair and Phi() is the standard cumulative distribution function. For mapping Illumina short-insert reads to the human genome, x is about 6-7 sigma away from the mean. Quartiles, mean, variance and x will be printed to the standard error output.</p>
 <h3>Memory Requirement</h3>
<p>With bwtsw algorithm, 5GB memory is required for indexing the complete human genome sequences. For short reads, the <b>aln</b> command uses ~3.2GB memory and the <b>sampe</b> command uses ~5.4GB.</p>
 <h3>Speed</h3>
<p>Indexing the human genome sequences takes 3 hours with bwtsw algorithm. Indexing smaller genomes with IS algorithms is faster, but requires more memory.</p>
<p>The speed of alignment is largely determined by the error rate of the query sequences (r). Firstly, BWA runs much faster for near perfect hits than for hits with many differences, and it stops searching for a hit with l+2 differences if a l-difference hit is found. This means BWA will be very slow if r is high because in this case BWA has to visit hits with many differences and looking for these hits is expensive. Secondly, the alignment algorithm behind makes the speed sensitive to [k log(N)/m], where k is the maximum allowed differences, N the size of database and m the length of a query. In practice, we choose k w.r.t. r and therefore r is the leading factor. I would not recommend to use BWA on data with r&gt;0.02.</p>
<p>Pairing is slower for shorter reads. This is mainly because shorter reads have more spurious hits and converting SA coordinates to chromosomal coordinates are very costly.</p>
 <h2>CHANGES IN BWA-0.6</h2>
<p>Since version 0.6, BWA has been able to work with a reference genome longer than 4GB. This feature makes it possible to integrate the forward and reverse complemented genome in one FM-index, which speeds up both BWA-short and BWA-SW. As a tradeoff, BWA uses more memory because it has to keep all positions and ranks in 64-bit integers, twice larger than 32-bit integers used in the previous versions.</p>
<p>The latest BWA-SW also works for paired-end reads longer than 100bp. In comparison to BWA-short, BWA-SW tends to be more accurate for highly unique reads and more robust to relative long INDELs and structural variants. Nonetheless, BWA-short usually has higher power to distinguish the optimal hit from many suboptimal hits. The choice of the mapping algorithm may depend on the application.</p>
 <h2>SEE ALSO</h2>
<p>BWA website &lt;http://bio-bwa.sourceforge.net&gt;, Samtools website &lt;http://samtools.sourceforge.net&gt;</p>
 <h2>AUTHOR</h2>
<p>Heng Li at the Sanger Institute wrote the key source codes and integrated the following codes for BWT construction: bwtsw &lt;http://i.cs.hku.hk/~ckwong3/bwtsw/&gt;, implemented by Chi-Kwong Wong at the University of Hong Kong and IS &lt;http://yuta.256.googlepages.com/sais&gt; originally proposed by Nong Ge &lt;http://www.cs.sysu.edu.cn/nong/&gt; at the Sun Yat-Sen University and implemented by Yuta Mori.</p>
 <h2>LICENSE AND CITATION</h2>
<p>The full BWA package is distributed under GPLv3 as it uses source codes from BWT-SW which is covered by GPL. Sorting, hash table, BWT and IS libraries are distributed under the MIT license.</p>
<p>If you use the BWA-backtrack algorithm, please cite the following paper:</p>
<p>Li H. and Durbin R. (2009) Fast and accurate short read alignment with Burrows-Wheeler transform. Bioinformatics, 25, 1754-1760. [PMID: 19451168]</p>
<p>If you use the BWA-SW algorithm, please cite:</p>
<p>Li H. and Durbin R. (2010) Fast and accurate long-read alignment with Burrows-Wheeler transform. Bioinformatics, 26, 589-595. [PMID: 20080505]</p>
<p>If you use BWA-MEM or the fastmap component of BWA, please cite:</p>
<p>Li H. (2013) Aligning sequence reads, clone sequences and assembly contigs with BWA-MEM. arXiv:1303.3997v1 [q-bio.GN].</p>
<p>It is likely that the BWA-MEM manuscript will not appear in a peer-reviewed journal.</p>
 <h2>HISTORY</h2>
<p>BWA is largely influenced by BWT-SW. It uses source codes from BWT-SW and mimics its binary file formats; BWA-SW resembles BWT-SW in several ways. The initial idea about BWT-based alignment also came from the group who developed BWT-SW. At the same time, BWA is different enough from BWT-SW. The short-read alignment algorithm bears no similarity to Smith-Waterman algorithm any more. While BWA-SW learns from BWT-SW, it introduces heuristics that can hardly be applied to the original algorithm. In all, BWA does not guarantee to find all local hits as what BWT-SW is designed to do, but it is much faster than BWT-SW on both short and long query sequences.</p>
<p>I started to write the first piece of codes on 24 May 2008 and got the initial stable version on 02 June 2008. During this period, I was acquainted that Professor Tak-Wah Lam, the first author of BWT-SW paper, was collaborating with Beijing Genomics Institute on SOAP2, the successor to SOAP (Short Oligonucleotide Analysis Package). SOAP2 has come out in November 2008. According to the SourceForge download page, the third BWT-based short read aligner, bowtie, was first released in August 2008. At the time of writing this manual, at least three more BWT-based short-read aligners are being implemented.</p>
<p>The BWA-SW algorithm is a new component of BWA. It was conceived in November 2008 and implemented ten months later.</p>
<p>The BWA-MEM algorithm is based on an algorithm finding super-maximal exact matches (SMEMs), which was first published with the fermi assembler paper in 2012. I first implemented the basic SMEM algorithm in the <b>fastmap</b> command for an experiment and then extended the basic algorithm and added the extension part in Feburary 2013 to make BWA-MEM a fully featured mapper.</p>
