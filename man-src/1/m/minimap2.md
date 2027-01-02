---
title: "minimap2(1)"
name: "minimap2"
section: "1"
letter: "m"
url: "/docs/linux/man/1-minimap2/"
description: "minimap2 – mapping and alignment between collections of DNA sequences"
---

<p>minimap2 – mapping and alignment between collections of DNA sequences</p> <h2>SYNOPSIS</h2>
<p>* Indexing the target sequences (optional):</p><p>minimap2 [-x preset] -d target.mmi target.fa minimap2 [-H] [-k kmer] [-w miniWinSize] [-I batchSize] -d target.mmi target.fa</p><p>* Long-read alignment with CIGAR:</p><p>minimap2 -a [-x preset] target.mmi query.fa &gt; output.sam minimap2 -c [-H] [-k kmer] [-w miniWinSize] [...] target.fa query.fa &gt; output.paf</p><p>* Long-read overlap without CIGAR:</p><p>minimap2 -x ava-ont [-t nThreads] target.fa query.fa &gt; output.paf</p><h2>DESCRIPTION</h2>
<p>Minimap2 is a fast sequence mapping and alignment program that can find overlaps between long noisy reads, or map long reads or their assemblies to a reference genome optionally with detailed alignment (i.e. CIGAR). At present, it works efficiently with query sequences from a few kilobases to ~100 megabases in length at a error rate ~15%. Minimap2 outputs in the PAF or the SAM format.</p> <h2>OPTIONS</h2> <h3>Indexing options</h3>
<dl> 
<dt><b>-k</b><i> INT</i></dt> 
<dd>Minimizer k-mer length [15]</dd> 
<dt><b>-w</b><i> INT</i></dt> 
<dd>Minimizer window size [10]. A minimizer is the smallest k-mer in a window of w consecutive k-mers.</dd> 
<dt><b>-j</b><i> INT</i></dt> 
<dd>Syncmer submer size [10]. Option <b>-j</b> and <b>-w</b> will override each: if <b>-w</b> is applied after <b>-j</b>, <b>-j</b> will have no effect, and vice versa.  </dd> 
<dt><b>-H</b></dt> 
<dd>Use homopolymer-compressed (HPC) minimizers. An HPC sequence is constructed by contracting homopolymer runs to a single base. An HPC minimizer is a minimizer on the HPC sequence.</dd> 
<dt><b>-I</b><i> NUM</i></dt> 
<dd>Load at most <i>NUM</i> target bases into RAM for indexing [8G]. If there are more than <i>NUM</i> bases in <i>target.fa</i>, minimap2 needs to read <i>query.fa</i> multiple times to map it against each batch of target sequences. This would create a multi-part index. <i>NUM</i> may be ending with k/K/m/M/g/G. NB: mapping quality is incorrect given a multi-part index. See also option <b>--split-prefix</b>.</dd> 
<dt><b>--idx-no-seq</b></dt> 
<dd>Don't store target sequences in the index. It saves disk space and memory but the index generated with this option will not work with <b>-a</b> or <b>-c</b>. When base-level alignment is not requested, this option is automatically applied.</dd> 
<dt><b>-d</b><i> FILE</i></dt> 
<dd>Save the minimizer index of <i>target.fa</i> to <i>FILE</i> [no dump]. Minimap2 indexing is fast. It can index the human genome in a couple of minutes. If even shorter startup time is desired, use this option to save the index. Indexing options are fixed in the index file. When an index file is provided as the target sequences, options <b>-H</b>, <b>-k</b>, <b>-w</b>, <b>-I</b> will be effectively overridden by the options stored in the index file.</dd> 
<dt><b>--alt</b><i> FILE</i></dt> 
<dd>List of ALT contigs [null]</dd> 
<dt><b>--alt-drop</b><i> FLOAT</i></dt> 
<dd>Drop ALT hits by <i>FLOAT</i> fraction when ranking and computing mapping quality [0.15]</dd>
</dl> <h3>Mapping options</h3>
<dl> 
<dt><b>-f</b><i> FLOAT</i><b>|</b><i>INT1</i><b>[,</b><i>INT2</i><b>]</b></dt> 
<dd>If fraction, ignore top <i>FLOAT</i> fraction of most frequent minimizers [0.0002]. If integer, ignore minimizers occuring more than <i>INT1</i> times. <i>INT2</i> is only effective in the <b>--sr</b> or <b>-xsr</b> mode, which sets the threshold for a second round of seeding.</dd> 
<dt><b>-U</b><i> INT1</i><b>[,</b><i>INT2</i><b>]</b></dt> 
<dd>Lower and upper bounds of k-mer occurrences [10,1000000]. The final k-mer occurrence threshold is max{<i>INT1</i>, min{<i>INT2</i>, <b>-f</b>}}. This option prevents excessively small or large <b>-f</b> estimated from the input reference. Available since r1034 and deprecating <b>--min-occ-floor</b> in earlier versions of minimap2.</dd> 
<dt><b>--q-occ-frac</b><i> FLOAT</i></dt> 
<dd>Discard a query minimizer if its occurrence is higher than <i>FLOAT</i> fraction of query minimizers and than the reference occurrence threshold [0.01]. Set 0 to disable. Available since r1105.</dd> 
<dt><b>-e</b><i> INT</i></dt> 
<dd>Sample a high-frequency minimizer every <i>INT</i> basepairs [500].</dd> 
<dt><b>-g</b><i> NUM</i></dt> 
<dd>Stop chain enlongation if there are no minimizers within <i>NUM</i>-bp [10k].</dd> 
<dt><b>-r</b><i> NUM1</i><b>[,</b><i>NUM2</i><b>]</b></dt> 
<dd>Bandwidth for chaining and base alignment [500,20k]. <i>NUM1</i> is used for initial chaining and alignment extension; <i>NUM2</i> for RMQ-based re-chaining and closing gaps in alignments.</dd> 
<dt><b>-n</b><i> INT</i></dt> 
<dd>Discard chains consisting of &lt;<i>INT</i> number of minimizers [3]</dd> 
<dt><b>-m</b><i> INT</i></dt> 
<dd>Discard chains with chaining score &lt;<i>INT</i> [40]. Chaining score equals the approximate number of matching bases minus a concave gap penalty. It is computed with dynamic programming.</dd> 
<dt><b>-D</b></dt> 
<dd>If query sequence name/length are identical to the target name/length, ignore diagonal anchors. This option also reduces DP-based extension along the diagonal.</dd> 
<dt><b>-P</b></dt> 
<dd>Retain all chains and don't attempt to set primary chains. Options <b>-p</b> and <b>-N</b> have no effect when this option is in use.</dd> 
<dt><b>--dual</b>=<b>yes</b>|<b>no</b></dt> 
<dd>If <b>no</b>, skip query-target pairs wherein the query name is lexicographically greater than the target name [yes]</dd> 
<dt><b>-X</b></dt> 
<dd>Equivalent to '<b>-DP</b> <b>--dual</b>=<b>no</b> <b>--no-long-join</b>'. Primarily used for all-vs-all read overlapping.</dd> 
<dt><b>-p</b><i> FLOAT</i></dt> 
<dd>Minimal secondary-to-primary score ratio to output secondary mappings [0.8]. Between two chains overlaping over half of the shorter chain (controlled by <b>-M</b>), the chain with a lower score is secondary to the chain with a higher score. If the ratio of the scores is below <i>FLOAT</i>, the secondary chain will not be outputted or extended with DP alignment later. This option has no effect when <b>-X</b> is applied.</dd> 
<dt><b>-N</b><i> INT</i></dt> 
<dd>Output at most <i>INT</i> secondary alignments [5]. This option has no effect when <b>-X</b> is applied.</dd> 
<dt><b>-G</b><i> NUM</i></dt> 
<dd>Maximum gap on the reference (effective with <b>-xsplice</b>/<b>--splice</b>). This option also changes the chaining and alignment band width to <i>NUM</i>. Increasing this option slows down spliced alignment. [200k]</dd> 
<dt><b>-F</b><i> NUM</i></dt> 
<dd>Maximum fragment length (aka insert size; effective with <b>-xsr</b>/<b>--frag</b>=<b>yes</b>) [800]</dd> 
<dt><b>-M</b><i> FLOAT</i></dt> 
<dd>Mark as secondary a chain that overlaps with a better chain by <i>FLOAT</i> or more of the shorter chain [0.5]</dd> 
<dt><b>--rmq</b>=<b>no</b>|<b>yes</b></dt> 
<dd>Use the minigraph chaining algorithm [no]. The minigraph algorithm is better for aligning contigs through long INDELs.</dd> 
<dt><b>--hard-mask-level</b></dt> 
<dd>Honor option <b>-M</b> and disable a heurstic to save unmapped subsequences and disables <b>--mask-len</b>.</dd> 
<dt><b>--mask-len</b><i> NUM</i></dt> 
<dd>Keep an alignment if dropping it leaves an unaligned region on query longer than <i>INT</i> [inf]. Effective without <b>--hard-mask-level</b>.</dd> 
<dt><b>--max-chain-skip</b><i> INT</i></dt> 
<dd>A heuristics that stops chaining early [25]. Minimap2 uses dynamic programming for chaining. The time complexity is quadratic in the number of seeds. This option makes minimap2 exits the inner loop if it repeatedly sees seeds already on chains. Set <i>INT</i> to a large number to switch off this heurstics.</dd> 
<dt><b>--max-chain-iter</b><i> INT</i></dt> 
<dd>Check up to <i>INT</i> partial chains during chaining [5000]. This is a heuristic to avoid quadratic time complexity in the worst case.</dd> 
<dt><b>--chain-gap-scale</b><i> FLOAT</i></dt> 
<dd>Scale of gap cost during chaining [1.0]</dd> 
<dt><b>--no-long-join</b></dt> 
<dd>Disable the long gap patching heuristic. When this option is applied, the maximum alignment gap is mostly controlled by <b>-r</b>.</dd> 
<dt><b>--splice</b></dt> 
<dd>Enable the splice alignment mode.</dd> 
<dt><b>--sr</b></dt> 
<dd>Enable short-read alignment heuristics. In the short-read mode, minimap2 applies a second round of chaining with a higher minimizer occurrence threshold if no good chain is found. In addition, minimap2 attempts to patch gaps between seeds with ungapped alignment.</dd> 
<dt><b>--split-prefix</b><i> STR</i></dt> 
<dd>Prefix to create temporary files. Typically used for a multi-part index.</dd> 
<dt><b>--frag</b>=<b>no</b>|<b>yes</b></dt> 
<dd>Whether to enable the fragment mode [no]</dd> 
<dt><b>--for-only</b></dt> 
<dd>Only map to the forward strand of the reference sequences. For paired-end reads in the forward-reverse orientation, the first read is mapped to forward strand of the reference and the second read to the reverse stand.</dd> 
<dt><b>--rev-only</b></dt> 
<dd>Only map to the reverse complement strand of the reference sequences.</dd> 
<dt><b>--heap-sort</b>=<b>no</b>|<b>yes</b></dt> 
<dd>If yes, sort anchors with heap merge, instead of radix sort. Heap merge is faster for short reads, but slower for long reads. [no]</dd> 
<dt><b>--no-pairing</b></dt> 
<dd>Treat two reads in a pair as independent reads. The mate related fields in SAM are still properly populated.</dd> 
<dt><b>--no-hash-name</b></dt> 
<dd>Produce the same alignment for identical sequences regardless of their sequence names.</dd>
</dl> <h3>Alignment options</h3>
<dl> 
<dt><b>-A</b><i> INT</i></dt> 
<dd>Matching score [2]</dd> 
<dt><b>-B</b><i> INT</i></dt> 
<dd>Mismatching penalty [4]</dd> 
<dt><b>-b</b><i> INT</i></dt> 
<dd>Mismatching penalty for transitions [same as <b>-B</b>].</dd> 
<dt><b>-O</b><i> INT1[,INT2]</i></dt> 
<dd>Gap open penalty [4,24]. If <i>INT2</i> is not specified, it is set to <i>INT1</i>.</dd> 
<dt><b>-E</b><i> INT1[,INT2]</i></dt> 
<dd>Gap extension penalty [2,1]. A gap of length <i>k</i> costs min{<i>O1</i>+<i>k</i>*<i>E1</i>,<i>O2</i>+<i>k</i>*<i>E2</i>}. In the splice mode, the second gap penalties are not used.</dd> 
<dt><b>-J</b><i> INT</i></dt> 
<dd>Splice model [1]. 0 for the original minimap2 splice model that always penalizes non-GT-AG splicing; 1 for the miniprot model that considers non-GT-AG. Option <b>-C</b> has no effect with the default <b>-J1</b>. <b>-J0</b>.</dd> 
<dt><b>-C</b><i> INT</i></dt> 
<dd>Cost for a non-canonical GT-AG splicing (effective with <b>--splice</b> <b>-J0</b>) [0].</dd> 
<dt><b>-z</b><i> INT1[,INT2]</i></dt> 
<dd>Truncate an alignment if the running alignment score drops too quickly along the diagonal of the DP matrix (diagonal X-drop, or Z-drop) [400,200]. If the drop of score is above <i>INT2</i>, minimap2 will reverse complement the query in the related region and align again to test small inversions. Minimap2 truncates alignment if there is an inversion or the drop of score is greater than <i>INT1</i>. Decrease <i>INT2</i> to find small inversions at the cost of performance and false positives. Increase <i>INT1</i> to improves the contiguity of alignment at the cost of poor alignment in the middle.</dd> 
<dt><b>-s</b><i> INT</i></dt> 
<dd>Minimal peak DP alignment score to output [40]. The peak score is computed from the final CIGAR. It is the score of the max scoring segment in the alignment and may be different from the total alignment score.</dd> 
<dt><b>-u</b><i> CHAR</i></dt> 
<dd>How to find canonical splicing sites GT-AG - <b>f</b>: transcript strand; <b>b</b>: both strands; <b>n</b>: no attempt to match GT-AG [n]</dd> 
<dt><b>--end-bonus</b><i> INT</i></dt> 
<dd>Score bonus when alignment extends to the end of the query sequence [0].</dd> 
<dt><b>--score-N</b><i> INT</i></dt> 
<dd>Score of a mismatch involving ambiguous bases [1].</dd> 
<dt><b>--splice-flank</b>=<b>yes</b>|<b>no</b></dt> 
<dd>Assume the next base to a <b>GT</b> donor site tends to be A/G (91% in human and 92% in mouse) and the preceding base to a <b>AG</b> acceptor tends to be C/T [no]. This trend is evolutionarily conservative, all the way to S. cerevisiae (PMID:18688272). Specifying this option generally leads to higher junction accuracy by several percents, so it is applied by default with <b>--splice</b>. However, the SIRV control does not honor this trend (only ~60%). This option reduces accuracy. If you are benchmarking minimap2 on SIRV data, please add <b>--splice-flank=no</b> to the command line.</dd> 
<dt><b>--junc-bed</b> FILE</dt> 
<dd>Gene annotations in the BED12 format (aka 12-column BED), or intron positions in 5-column BED. With this option, minimap2 prefers splicing in annotations. BED12 file can be converted from GTF/GFF3 with `paftools.js gff2bed anno.gtf' [].</dd> 
<dt><b>--junc-bonus</b> INT</dt> 
<dd>Score bonus for a splice donor or acceptor found in annotation (effective with <b>--junc-bed</b>) [9].</dd> 
<dt><b>--end-seed-pen</b><i> INT</i></dt> 
<dd>Drop a terminal anchor if <i>s</i>&lt;log(<i>g</i>)+<i>INT</i>, where <i>s</i> is the local alignment score around the anchor and <i>g</i> the length of the terminal gap in the chain. This option is only effective with <b>--splice</b>. It helps to avoid tiny terminal exons. [6]</dd> 
<dt><b>--no-end-flt</b></dt> 
<dd>Don't filter seeds towards the ends of chains before performing base-level alignment.</dd> 
<dt><b>--cap-sw-mem</b><i> NUM</i></dt> 
<dd>Skip alignment if the DP matrix size is above <i>NUM</i>. Set 0 to disable [100m].</dd> 
<dt><b>--cap-kalloc</b><i> NUM</i></dt> 
<dd>Free thread-local kalloc memory reservoir if after the alignment the size of the reservoir above <i>NUM</i>. Set 0 to disable [0].</dd>
</dl> <h3>Input/output options</h3>
<dl> 
<dt><b>-a</b></dt> 
<dd>Generate CIGAR and output alignments in the SAM format. Minimap2 outputs in PAF by default.</dd> 
<dt><b>-o</b><i> FILE</i></dt> 
<dd>Output alignments to <i>FILE</i> [stdout].</dd> 
<dt><b>-Q</b></dt> 
<dd>Ignore base quality in the input file.</dd> 
<dt><b>-L</b></dt> 
<dd>Write CIGAR with &gt;65535 operators at the CG tag. Older tools are unable to convert alignments with &gt;65535 CIGAR ops to BAM. This option makes minimap2 SAM compatible with older tools. Newer tools recognizes this tag and reconstruct the real CIGAR in memory.</dd> 
<dt><b>-R</b><i> STR</i></dt> 
<dd>SAM read group line in a format like <b>@RG\tID:foo\tSM:bar</b> [].</dd> 
<dt><b>-y</b></dt> 
<dd>Copy input FASTA/Q comments to output.</dd> 
<dt><b>-c</b></dt> 
<dd>Generate CIGAR. In PAF, the CIGAR is written to the `cg' custom tag.</dd> 
<dt><b>--cs[=</b><i>STR</i><b>]</b></dt> 
<dd>Output the <b>cs</b> tag. <i>STR</i> can be either <i>short</i> or <i>long</i>. If no <i>STR</i> is given, <i>short</i> is assumed. [none]</dd> 
<dt><b>--MD</b></dt> 
<dd>Output the MD tag (see the SAM spec).</dd> 
<dt><b>--eqx</b></dt> 
<dd>Output =/X CIGAR operators for sequence match/mismatch.</dd> 
<dt><b>-Y</b></dt> 
<dd>In SAM output, use soft clipping for supplementary alignments.</dd> 
<dt><b>--secondary-seq</b></dt> 
<dd>In SAM output, show query sequences for secondary alignments.</dd> 
<dt><b>--seed</b><i> INT</i></dt> 
<dd>Integer seed for randomizing equally best hits. Minimap2 hashes <i>INT</i> and read name when choosing between equally best hits. [11]</dd> 
<dt><b>-t</b><i> INT</i></dt> 
<dd>Number of threads [3]. Minimap2 uses at most three threads when indexing target sequences, and uses up to <i>INT</i>+1 threads when mapping (the extra thread is for I/O, which is frequently idle and takes little CPU time).</dd> 
<dt><b>-2</b></dt> 
<dd>Use two I/O threads during mapping. By default, minimap2 uses one I/O thread. When I/O is slow (e.g. piping to gzip, or reading from a slow pipe), the I/O thread may become the bottleneck. Apply this option to use one thread for input and another thread for output, at the cost of increased peak RAM.</dd> 
<dt><b>-K</b><i> NUM</i></dt> 
<dd>Number of bases loaded into memory to process in a mini-batch [500M]. Similar to option <b>-I</b>, K/M/G/k/m/g suffix is accepted. A large <i>NUM</i> helps load balancing in the multi-threading mode, at the cost of increased memory.</dd> 
<dt><b>--secondary</b>=<b>yes</b>|<b>no</b></dt> 
<dd>Whether to output secondary alignments [yes]</dd> 
<dt><b>--max-qlen</b><i> NUM</i></dt> 
<dd>Filter out query sequences longer than <i>NUM</i>.</dd> 
<dt><b>--paf-no-hit</b></dt> 
<dd>In PAF, output unmapped queries; the strand and the reference name fields are set to `*'. Warning: some paftools.js commands may not work with such output for the moment.</dd> 
<dt><b>--sam-hit-only</b></dt> 
<dd>In SAM, don't output unmapped reads.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version number to stdout</dd>
</dl> <h3>Preset options</h3>
<dl> 
<dt><b>-x</b><i> STR</i></dt> 
<dd>Preset []. This option applies multiple options at the same time. It should be applied before other options because options applied later will overwrite the values set by <b>-x</b>. Available <i>STR</i> are:</dd>
</dl> <dl> 
<dt><b>map-ont</b></dt> 
<dd>Align noisy long reads of ~10% error rate to a reference genome. This is the default mode.</dd> 
<dt><b>lr:hq</b></dt> 
<dd>Align accurate long reads (error rate &lt;1%) to a reference genome (<b>-k19</b> <b>-w19 -U50,500</b> <b>-g10k</b>). This was recommended by ONT developers for recent Nanopore reads produced with chemistry v14 that can reach ~99% in accuracy. It was shown to work better for accurate Nanopore reads than <b>map-hifi</b>.</dd> 
<dt><b>map-hifi</b></dt> 
<dd>Align PacBio high-fidelity (HiFi) reads to a reference genome (<b>-xlr:hq</b> <b>-A1 -B4 -O6,26 -E2,1</b> <b>-s200</b>). It differs from <b>lr:hq</b> only in scoring. It has not been tested whether <b>lr:hq</b> would work better for PacBio HiFi reads.</dd> 
<dt><b>map-pb</b></dt> 
<dd>Align older PacBio continuous long (CLR) reads to a reference genome (<b>-Hk19</b>). Note that this data type is effectively deprecated by HiFi. Unless you work on very old data, you probably want to use <b>map-hifi</b> or <b>lr:hq</b>.</dd> 
<dt><b>map-iclr</b></dt> 
<dd>Align Illumina Complete Long Reads (ICLR) to a reference genome (<b>-k19</b> <b>-B6 -b4</b> <b>-O10,50</b>). This was recommended by Illumina developers.</dd> 
<dt><b>asm5</b></dt> 
<dd>Long assembly to reference mapping (<b>-k19</b> <b>-w19 -U50,500 --rmq -r1k,100k -g10k -A1 -B19 -O39,81 -E3,1 -s200 -z200</b> <b>-N50</b>). Typically, the alignment will not extend to regions with 5% or higher sequence divergence. Use this preset if the average divergence is not much higher than 0.1%.</dd> 
<dt><b>asm10</b></dt> 
<dd>Long assembly to reference mapping (<b>-k19</b> <b>-w19 -U50,500 --rmq -r1k,100k -g10k -A1 -B9 -O16,41 -E2,1 -s200 -z200</b> <b>-N50</b>). Use this if the average divergence is around 1%.</dd> 
<dt><b>asm20</b></dt> 
<dd>Long assembly to reference mapping (<b>-k19</b> <b>-w10 -U50,500 --rmq -r1k,100k -g10k -A1 -B4 -O6,26 -E2,1 -s200 -z200</b> <b>-N50</b>). Use this if the average divergence is around several percent.</dd> 
<dt><b>splice</b></dt> 
<dd>Long-read spliced alignment (<b>-k15</b> <b>-w5 --splice -g2k -G200k -A1 -B2 -O2,32 -E1,0 -C9 -z200 -ub --junc-bonus=9 --cap-sw-mem=0</b> <b>--splice-flank=yes</b>). In the splice mode, 1) long deletions are taken as introns and represented as the `<b>N</b>' CIGAR operator; 2) long insertions are disabled; 3) deletion and insertion gap costs are different during chaining; 4) the computation of the `<b>ms</b>' tag ignores introns to demote hits to pseudogenes.</dd> 
<dt><b>splice:hq</b></dt> 
<dd>Spliced alignment for accurate long RNA-seq reads such as PacBio iso-seq (<b>-xsplice</b> <b>-C5 -O6,24</b> <b>-B4</b>).</dd> 
<dt><b>sr</b></dt> 
<dd>Short-read alignment without splicing (<b>-k21</b> <b>-w11 --sr --frag=yes -A2 -B8 -O12,32 -E2,1 -b0 -r100 -p.5 -N20 -f1000,5000 -n2 -m25</b> <b>-s40 -g100 -2K50m --heap-sort=yes</b> <b>--secondary=no</b>).</dd> 
<dt><b>ava-pb</b></dt> 
<dd>PacBio CLR all-vs-all overlap mapping (<b>-Hk19</b> <b>-Xw5 -e0</b> <b>-m100</b>).</dd> 
<dt><b>ava-ont</b></dt> 
<dd>Oxford Nanopore all-vs-all overlap mapping (<b>-k15</b> <b>-Xw5 -e0 -m100</b> <b>-r2k</b>).</dd>
</dl> <h3>Miscellaneous options</h3>
<dl> 
<dt><b>--no-kalloc</b></dt> 
<dd>Use the libc default allocator instead of the kalloc thread-local allocator. This debugging option is mostly used with Valgrind to detect invalid memory accesses. Minimap2 runs slower with this option, especially in the multi-threading mode.</dd> 
<dt><b>--print-qname</b></dt> 
<dd>Print query names to stderr, mostly to see which query is crashing minimap2.</dd> 
<dt><b>--print-seeds</b></dt> 
<dd>Print seed positions to stderr, for debugging only.</dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>Minimap2 outputs mapping positions in the Pairwise mApping Format (PAF) by default. PAF is a TAB-delimited text format with each line consisting of at least 12 fields as are described in the following table:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Col</b></td> <td style="text-align: center; border-right-style: solid;"><b>Type</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">1</td> <td style="text-align: center; border-right-style: solid;">string</td> <td>Query sequence name</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">2</td> <td style="text-align: center; border-right-style: solid;">int</td> <td>Query sequence length</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">3</td> <td style="text-align: center; border-right-style: solid;">int</td> <td>Query start coordinate (0-based)</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">4</td> <td style="text-align: center; border-right-style: solid;">int</td> <td>Query end coordinate (0-based)</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">5</td> <td style="text-align: center; border-right-style: solid;">char</td> <td>`+' if query/target on the same strand; `-' if opposite</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">6</td> <td style="text-align: center; border-right-style: solid;">string</td> <td>Target sequence name</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">7</td> <td style="text-align: center; border-right-style: solid;">int</td> <td>Target sequence length</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">8</td> <td style="text-align: center; border-right-style: solid;">int</td> <td>Target start coordinate on the original strand</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">9</td> <td style="text-align: center; border-right-style: solid;">int</td> <td>Target end coordinate on the original strand</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">10</td> <td style="text-align: center; border-right-style: solid;">int</td> <td>Number of matching bases in the mapping</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">11</td> <td style="text-align: center; border-right-style: solid;">int</td> <td>Number bases, including gaps, in the mapping</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">12</td> <td style="text-align: center; border-right-style: solid;">int</td> <td>Mapping quality (0-255 with 255 for missing)</td> </tr>
</table>

<p>When alignment is available, column 11 gives the total number of sequence matches, mismatches and gaps in the alignment; column 10 divided by column 11 gives the BLAST-like alignment identity. When alignment is unavailable, these two columns are approximate. PAF may optionally have additional fields in the SAM-like typed key-value format. Minimap2 may output the following tags:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Tag</b></td> <td style="text-align: center; border-right-style: solid;"><b>Type</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">tp</td> <td style="text-align: center; border-right-style: solid;">A</td> <td>Type of aln: P/primary, S/secondary and I,i/inversion</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">cm</td> <td style="text-align: center; border-right-style: solid;">i</td> <td>Number of minimizers on the chain</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">s1</td> <td style="text-align: center; border-right-style: solid;">i</td> <td>Chaining score</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">s2</td> <td style="text-align: center; border-right-style: solid;">i</td> <td>Chaining score of the best secondary chain</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">NM</td> <td style="text-align: center; border-right-style: solid;">i</td> <td>Total number of mismatches and gaps in the alignment</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">MD</td> <td style="text-align: center; border-right-style: solid;">Z</td> <td>To generate the ref sequence in the alignment</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">AS</td> <td style="text-align: center; border-right-style: solid;">i</td> <td>DP alignment score</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">SA</td> <td style="text-align: center; border-right-style: solid;">Z</td> <td>List of other supplementary alignments</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">ms</td> <td style="text-align: center; border-right-style: solid;">i</td> <td>DP score of the max scoring segment in the alignment</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">nn</td> <td style="text-align: center; border-right-style: solid;">i</td> <td>Number of ambiguous bases in the alignment</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">ts</td> <td style="text-align: center; border-right-style: solid;">A</td> <td>Transcript strand (splice mode only)</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">cg</td> <td style="text-align: center; border-right-style: solid;">Z</td> <td>CIGAR string (only in PAF)</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">cs</td> <td style="text-align: center; border-right-style: solid;">Z</td> <td>Difference string</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">dv</td> <td style="text-align: center; border-right-style: solid;">f</td> <td>Approximate per-base sequence divergence</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">de</td> <td style="text-align: center; border-right-style: solid;">f</td> <td>Gap-compressed per-base sequence divergence</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">rl</td> <td style="text-align: center; border-right-style: solid;">i</td> <td>Length of query regions harboring repetitive seeds</td> </tr>
</table>

<p>The <b>cs</b> tag encodes difference sequences in the short form or the entire query <i>AND</i> reference sequences in the long form. It consists of a series of operations:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Op</b></td> <td style="text-align: center; border-right-style: solid;"><b>Regex</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td style="text-align: right; border-right-style: solid;"> =</td> <td style="border-right-style: solid;">[ACGTN]+</td> <td>Identical sequence (long form)</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;"> :</td> <td style="border-right-style: solid;">[0-9]+</td> <td>Identical sequence length</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;"> *</td> <td style="border-right-style: solid;">[acgtn][acgtn]</td> <td>Substitution: ref to query</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;"> +</td> <td style="border-right-style: solid;">[acgtn]+</td> <td>Insertion to the reference</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;"> -</td> <td style="border-right-style: solid;">[acgtn]+</td> <td>Deletion from the reference</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;"> ~</td> <td style="border-right-style: solid;">[acgtn]{2}[0-9]+[acgtn]{2}</td> <td>Intron length and splice signal</td> </tr>
</table>
 <h2>LIMITATIONS</h2>
<dl> 
<dt>*</dt> 
<dd>Minimap2 may produce suboptimal alignments through long low-complexity regions where seed positions may be suboptimal. This should not be a big concern because even the optimal alignment may be wrong in such regions.</dd> 
<dt>*</dt> 
<dd>Minimap2 requires SSE2 or NEON instructions to compile. It is possible to add non-SSE2/NEON support, but it would make minimap2 slower by several times.</dd>
</dl> <h2>SEE ALSO</h2>
<p>miniasm(1), minimap(1), <a href="/docs/linux/man/1-bwa/">bwa</a>(1).</p>
