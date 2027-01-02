---
title: "bbmap.sh(1)"
name: "bbmap-sh"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bbmap-sh/"
description: "bbmap.sh – Fast and accurate splice-aware read aligner."
---

<p>bbmap.sh – Fast and accurate splice-aware read aligner.</p> <h2>SYNOPSIS</h2>
<p>To index:</p><dl> 
 
<dd><b>bbmap.sh</b> ref=&lt;reference fasta&gt;</dd>
</dl><p>To map:</p><dl> 
 
<dd><b>bbmap.sh</b> in=&lt;reads&gt; out=&lt;output sam&gt;</dd>
</dl><p>To map without writing an index:</p><dl> 
 
<dd><b>bbmap.sh</b> ref=&lt;reference fasta&gt; in=&lt;reads&gt; out=&lt;output sam&gt; nodisk</dd>
</dl><h2>OPTIONS</h2>
<p>in=stdin will accept reads from standard in, and out=stdout will write to standard out, but file extensions are still needed to specify the format of the input and output files e.g. in=stdin.fa.gz will read gzipped fasta from standard in; out=stdout.sam.gz will write gzipped sam.</p> <h3>Indexing Parameters (required when building the index):</h3>
<dl> 
<dt>nodisk=f</dt> 
<dd>Set to true to build index in memory and write nothing to disk except output.</dd> 
<dt>ref=&lt;file&gt;</dt> 
<dd>Specify the reference sequence. Only do this ONCE, when building the index (unless using 'nodisk').</dd> 
<dt>build=1</dt> 
<dd>If multiple references are indexed in the same directory, each needs a unique numeric ID (unless using 'nodisk').</dd> 
<dt>k=13</dt> 
<dd>Kmer length, range 8-15. Longer is faster but uses more memory. Shorter is more sensitive.</dd>
<dd>If indexing and mapping are done in two steps, K should be specified each time.</dd></dl>
<dl> 
<dt>path=&lt;.&gt;</dt> 
<dd>Specify the location to write the index, if you don't want it in the current working directory.</dd> 
<dt>usemodulo=f</dt> 
<dd>Throw away ~80% of kmers based on remainder modulo a number (reduces RAM by 50% and sensitivity slightly). Should be enabled both when building the index AND when mapping.</dd> 
<dt>rebuild=f</dt> 
<dd>Force a rebuild of the index (ref= should be set).</dd>
</dl> <h3>Input Parameters:</h3>
<dl> 
<dt>build=1</dt> 
<dd>Designate index to use. Corresponds to the number specified when building the index.</dd> 
<dt>in=&lt;file&gt;</dt> 
<dd>Primary reads input; required parameter.</dd> 
<dt>in2=&lt;file&gt;</dt> 
<dd>For paired reads in two files.</dd> 
<dt>interleaved=auto</dt> 
<dd>True forces paired/interleaved input; false forces single-ended mapping. If not specified, interleaved status will be autodetected from read names.</dd> 
<dt>fastareadlen=500</dt> 
<dd>Break up FASTA reads longer than this. Max is 500 for BBMap and 6000 for BBMapPacBio. Only works for FASTA input (use 'maxlen' for FASTQ input). The default for <b>bbmap.sh</b> is 500, and for <b>mapPacBio.sh</b> is 6000.</dd> 
<dt>unpigz=f</dt> 
<dd>Spawn a pigz (parallel gzip) process for faster decompression than using Java. Requires pigz to be installed.</dd> 
<dt>touppercase=t</dt> 
<dd>(tuc) Convert lowercase letters in reads to upper case (otherwise they will not match the reference).</dd>
</dl> <h3>Sampling Parameters:</h3>
<dl> 
<dt>reads=-1</dt> 
<dd>Set to a positive number N to only process the first N reads (or pairs), then quit. <b>-1</b> means use all reads.</dd> 
<dt>samplerate=1</dt> 
<dd>Set to a number from 0 to 1 to randomly select that fraction of reads for mapping. 1 uses all reads.</dd> 
<dt>skipreads=0</dt> 
<dd>Set to a number N to skip the first N reads (or pairs), then map the rest.</dd>
</dl> <h3>Mapping Parameters:</h3>
<dl> 
<dt>fast=f</dt> 
<dd>This flag is a macro which sets other parameters to run faster, at reduced sensitivity. Bad for RNA-seq.</dd> 
<dt>slow=f</dt> 
<dd>This flag is a macro which sets other parameters to run slower, at greater sensitivity. 'vslow' is even slower.</dd> 
<dt>maxindel=16000</dt> 
<dd>Don't look for indels longer than this. Lower is faster.</dd>
<dd>Set to &gt;=100k for RNAseq with long introns like mammals.</dd></dl>
<dl> 
<dt>strictmaxindel=f</dt> 
<dd>When enabled, do not allow indels longer than 'maxindel'.</dd>
<dd>By default these are not sought, but may be found anyway.</dd></dl>
<dl> 
<dt>tipsearch=100</dt> 
<dd>Look this far for read-end deletions with anchors shorter than K, using brute force.</dd> 
<dt>minid=0.76</dt> 
<dd>Approximate minimum alignment identity to look for.</dd>
<dd>Higher is faster and less sensitive.</dd></dl>
<dl> 
<dt>minhits=1</dt> 
<dd>Minimum number of seed hits required for candidate sites.</dd>
<dd>Higher is faster.</dd></dl>
<dl> 
<dt>local=f</dt> 
<dd>Set to true to use local, rather than global, alignments.</dd>
<dd>This will soft-clip ugly ends of poor alignments.</dd></dl>
<dl> 
<dt>perfectmode=f</dt> 
<dd>Allow only perfect mappings when set to true (very fast).</dd> 
<dt>semiperfectmode=f</dt> 
<dd>Allow only perfect and semiperfect (perfect except for N's in the reference) mappings.</dd> 
<dt>threads=auto</dt> 
<dd>(t) Set to number of threads desired. By default, uses all cores available.</dd> 
<dt>ambiguous=best</dt> 
<dd>(ambig) Set behavior on ambiguously-mapped reads (with</dd>
<dd>multiple top-scoring mapping locations).</dd> 
 
<dd>best (use the first best site)</dd> 
 
<dd>toss (consider unmapped)</dd> 
 
<dd>random (select one top-scoring site randomly)</dd> 
 
<dd>all (retain all top-scoring sites)</dd></dl>
<dl> 
<dt>samestrandpairs=f</dt> 
<dd>(ssp) Specify whether paired reads should map to the same strand or opposite strands.</dd> 
<dt>requirecorrectstrand=t</dt> 
<dd>(rcs) Forbid pairing of reads without correct strand orientation.</dd>
<dd>Set to false for long-mate-pair libraries.</dd></dl>
<dl> 
<dt>killbadpairs=f</dt> 
<dd>(kbp) If a read pair is mapped with an inappropriate insert size or orientation, the read with the lower mapping quality is marked unmapped.</dd> 
<dt>pairedonly=f</dt> 
<dd>(po) Treat unpaired reads as unmapped. Thus they will be sent to 'outu' but not 'outm'.</dd> 
<dt>rcomp=f</dt> 
<dd>Reverse complement both reads prior to mapping (for LMP outward-facing libraries).</dd> 
<dt>rcompmate=f</dt> 
<dd>Reverse complement read2 prior to mapping.</dd> 
<dt>pairlen=32000</dt> 
<dd>Set max allowed distance between paired reads.</dd>
<dd>(insert size)=(pairlen)+(read1 length)+(read2 length)</dd></dl>
<dl> 
<dt>rescuedist=1200</dt> 
<dd>Don't try to rescue paired reads if avg. insert size greater than this. Lower is faster.</dd> 
<dt>rescuemismatches=32</dt> 
<dd>Maximum mismatches allowed in a rescued read. Lower is faster.</dd> 
<dt>averagepairdist=100</dt> 
<dd>(apd) Initial average distance between paired reads.</dd>
<dd>Varies dynamically; does not need to be specified.</dd></dl>
<dl> 
<dt>deterministic=f</dt> 
<dd>Run in deterministic mode. In this case it is good to set averagepairdist. BBMap is deterministic without this flag if using single-ended reads, or run singlethreaded.</dd> 
<dt>bandwidthratio=0</dt> 
<dd>(bwr) If above zero, restrict alignment band to this fraction of read length. Faster but less accurate.</dd> 
<dt>bandwidth=0</dt> 
<dd>(bw) Set the bandwidth directly. fraction of read length. Faster but less accurate.</dd> 
<dt>usejni=f</dt> 
<dd>(jni) Do alignments faster, in C code. Requires compiling the C code; details are in <i>/jni/README.txt</i>.</dd> 
<dt>maxsites2=800</dt> 
<dd>Don't analyze (or print) more than this many alignments per read.</dd> 
<dt>ignorefrequentkmers=t</dt> 
<dd>(ifk) Discard low-information kmers that occur often.</dd> 
<dt>excludefraction=0.03</dt> 
<dd>(ef) Fraction of kmers to ignore. For example, 0.03 will ignore the most common 3% of kmers.</dd> 
<dt>greedy=t</dt> 
<dd>Use a greedy algorithm to discard the least-useful kmers on a per-read basis.</dd> 
<dt>kfilter=0</dt> 
<dd>If positive, potential mapping sites must have at least this many consecutive exact matches.</dd>
</dl> <h3>Quality and Trimming Parameters:</h3>
<dl> 
<dt>qin=auto</dt> 
<dd>Set to 33 or 64 to specify input quality value ASCII offset. 33 is Sanger, 64 is old Solexa.</dd> 
<dt>qout=auto</dt> 
<dd>Set to 33 or 64 to specify output quality value ASCII offset (only if output format is fastq).</dd> 
<dt>qtrim=f</dt> 
<dd>Quality-trim ends before mapping. Options are:&quot; 'f' (false), 'l' (left), 'r' (right), and 'lr' (both).</dd> 
<dt>untrim=f</dt> 
<dd>Undo trimming after mapping. Untrimmed bases will be soft-clipped in cigar strings.</dd> 
<dt>trimq=6</dt> 
<dd>Trim regions with average quality below this (phred algorithm).</dd> 
<dt>mintrimlength=60</dt> 
<dd>(mintl) Don't trim reads to be shorter than this.</dd> 
<dt>fakefastaquality=-1</dt> 
<dd>(ffq) Set to a positive number 1-50 to generate fake quality strings for fasta input reads.</dd> 
<dt>ignorebadquality=f</dt> 
<dd>(ibq) Keep going, rather than crashing, if a read has out-of-range quality values.</dd> 
<dt>usequality=t</dt> 
<dd>Use quality scores when determining which read kmers to use as seeds.</dd> 
<dt>minaveragequality=0</dt> 
<dd>(maq) Do not map reads with average quality below this.</dd> 
<dt>maqb=0</dt> 
<dd>If positive, calculate maq from this many initial bases.</dd>
</dl> <h3>Output Parameters:</h3>
<dl> 
<dt>out=&lt;file&gt;</dt> 
<dd>Write all reads to this file.</dd> 
<dt>outu=&lt;file&gt;</dt> 
<dd>Write only unmapped reads to this file. Does not include unmapped paired reads with a mapped mate.</dd> 
<dt>outm=&lt;file&gt;</dt> 
<dd>Write only mapped reads to this file. Includes unmapped paired reads with a mapped mate.</dd> 
<dt>mappedonly=f</dt> 
<dd>If true, treats 'out' like 'outm'.</dd> 
<dt>bamscript=&lt;file&gt;</dt> 
<dd>(bs) Write a shell script to &lt;file&gt; that will turn the sam output into a sorted, indexed bam file.</dd> 
<dt>ordered=f</dt> 
<dd>Set to true to output reads in same order as input. Slower and uses more memory.</dd> 
<dt>overwrite=f</dt> 
<dd>(ow) Allow process to overwrite existing files.</dd> 
<dt>secondary=f</dt> 
<dd>Print secondary alignments.</dd> 
<dt>sssr=0.95</dt> 
<dd>(secondarysitescoreratio) Print only secondary alignments with score of at least this fraction of primary.</dd> 
<dt>ssao=f</dt> 
<dd>(secondarysiteasambiguousonly) Only print secondary alignments for ambiguously-mapped reads.</dd> 
<dt>maxsites=5</dt> 
<dd>Maximum number of total alignments to print per read. Only relevant when secondary=t.</dd> 
<dt>quickmatch=f</dt> 
<dd>Generate cigar strings more quickly.</dd> 
<dt>trimreaddescriptions=f</dt> 
<dd>(trd) Truncate read and ref names at the first whitespace, assuming that the remainder is a comment or description.</dd> 
<dt>ziplevel=2</dt> 
<dd>(zl) Compression level for zip or gzip output.</dd> 
<dt>pigz=f</dt> 
<dd>Spawn a pigz (parallel gzip) process for faster compression than Java. Requires pigz to be installed.</dd> 
<dt>machineout=f</dt> 
<dd>Set to true to output statistics in machine-friendly 'key=value' format.</dd> 
<dt>printunmappedcount=f</dt> 
<dd>Print the total number of unmapped reads and bases.</dd>
<dd>If input is paired, the number will be of pairs for which both reads are unmapped.</dd></dl>
<dl> 
<dt>showprogress=0</dt> 
<dd>If positive, print a '.' every X reads.</dd> 
<dt>showprogress2=0</dt> 
<dd>If positive, print the number of seconds since the last progress update (instead of a '.').</dd> 
<dt>renamebyinsert=f</dt> 
<dd>Renames reads based on their mapped insert size.</dd>
</dl> <h3>Bloom-Filtering Parameters (bloomfilter.sh is the standalone version).</h3>
<dl> 
<dt>bloom=f</dt> 
<dd>Use a Bloom filter to ignore reads not sharing kmers with the reference. This uses more memory, but speeds mapping when most reads don't match the reference.</dd> 
<dt>bloomhashes=2</dt> 
<dd>Number of hash functions.</dd> 
<dt>bloomminhits=3</dt> 
<dd>Number of consecutive hits to be considered matched.</dd> 
<dt>bloomk=31</dt> 
<dd>Bloom filter kmer length.</dd> 
<dt>bloomserial=t</dt> 
<dd>Use the serialized Bloom filter for greater loading speed, if available. If not, generate and write one.</dd>
</dl> <h3>Post-Filtering Parameters:</h3>
<dl> 
<dt>idfilter=0</dt> 
<dd>Independent of minid; sets exact minimum identity allowed for alignments to be printed. Range 0 to 1.</dd> 
<dt>subfilter=-1</dt> 
<dd>Ban alignments with more than this many substitutions.</dd> 
<dt>insfilter=-1</dt> 
<dd>Ban alignments with more than this many insertions.</dd> 
<dt>delfilter=-1</dt> 
<dd>Ban alignments with more than this many deletions.</dd> 
<dt>indelfilter=-1</dt> 
<dd>Ban alignments with more than this many indels.</dd> 
<dt>editfilter=-1</dt> 
<dd>Ban alignments with more than this many edits.</dd> 
<dt>inslenfilter=-1</dt> 
<dd>Ban alignments with an insertion longer than this.</dd> 
<dt>dellenfilter=-1</dt> 
<dd>Ban alignments with a deletion longer than this.</dd> 
<dt>nfilter=-1</dt> 
<dd>Ban alignments with more than this many ns. This includes nocall, noref, and off scaffold ends.</dd>
</dl> <h3>Sam flags and settings:</h3>
<dl> 
<dt>noheader=f</dt> 
<dd>Disable generation of header lines.</dd> 
<dt>sam=1.4</dt> 
<dd>Set to 1.4 to write Sam version 1.4 cigar strings, with = and X, or 1.3 to use M.</dd> 
<dt>saa=t</dt> 
<dd>(secondaryalignmentasterisks) Use asterisks instead of bases for sam secondary alignments.</dd> 
<dt>cigar=t</dt> 
<dd>Set to 'f' to skip generation of cigar strings (faster).</dd> 
<dt>keepnames=f</dt> 
<dd>Keep original names of paired reads, rather than ensuring both reads have the same name.</dd> 
<dt>intronlen=999999999</dt> 
<dd>Set to a lower number like 10 to change 'D' to 'N' in cigar strings for deletions of at least that length.</dd> 
<dt>rgid=</dt> 
<dd>Set readgroup ID. All other readgroup fields can be set similarly, with the flag rgXX= If you set a readgroup flag to the word 'filename', e.g. rgid=filename, the input file name will be used.</dd> 
<dt>mdtag=f</dt> 
<dd>Write MD tags.</dd> 
<dt>nhtag=f</dt> 
<dd>Write NH tags.</dd> 
<dt>xmtag=f</dt> 
<dd>Write XM tags (may only work correctly with ambig=all).</dd> 
<dt>amtag=f</dt> 
<dd>Write AM tags.</dd> 
<dt>nmtag=f</dt> 
<dd>Write NM tags.</dd> 
<dt>xstag=f</dt> 
<dd>Set to 'xs=fs', 'xs=ss', or 'xs=us' to write XS tags for RNAseq using firststrand, secondstrand, or unstranded libraries. Needed by Cufflinks. JGI mainly uses 'firststrand'.</dd> 
<dt>stoptag=f</dt> 
<dd>Write a tag indicating read stop location, prefixed by YS:i:</dd> 
<dt>lengthtag=f</dt> 
<dd>Write a tag indicating (query,ref) alignment lengths, prefixed by YL:Z:</dd> 
<dt>idtag=f</dt> 
<dd>Write a tag indicating percent identity, prefixed by YI:f:</dd> 
<dt>inserttag=f</dt> 
<dd>Write a tag indicating insert size, prefixed by X8:Z:</dd> 
<dt>scoretag=f</dt> 
<dd>Write a tag indicating BBMap's raw score, prefixed by YR:i:</dd> 
<dt>timetag=f</dt> 
<dd>Write a tag indicating this read's mapping time, prefixed by X0:i:</dd> 
<dt>boundstag=f</dt> 
<dd>Write a tag indicating whether either read in the pair goes off the end of the reference, prefixed by XB:Z:</dd> 
<dt>notags=f</dt> 
<dd>Turn off all optional tags.</dd>
</dl> <h3>Histogram and statistics output parameters:</h3>
<dl> 
<dt>scafstats=&lt;file&gt;</dt> 
<dd>Statistics on how many reads mapped to which scaffold.</dd> 
<dt>refstats=&lt;file&gt;</dt> 
<dd>Statistics on how many reads mapped to which reference file; only for BBSplit.</dd> 
<dt>sortscafs=t</dt> 
<dd>Sort scaffolds or references by read count.</dd> 
<dt>bhist=&lt;file&gt;</dt> 
<dd>Base composition histogram by position.</dd> 
<dt>qhist=&lt;file&gt;</dt> 
<dd>Quality histogram by position.</dd> 
<dt>aqhist=&lt;file&gt;</dt> 
<dd>Histogram of average read quality.</dd> 
<dt>bqhist=&lt;file&gt;</dt> 
<dd>Quality histogram designed for box plots.</dd> 
<dt>lhist=&lt;file&gt;</dt> 
<dd>Read length histogram.</dd> 
<dt>ihist=&lt;file&gt;</dt> 
<dd>Write histogram of insert sizes (for paired reads).</dd> 
<dt>ehist=&lt;file&gt;</dt> 
<dd>Errors-per-read histogram.</dd> 
<dt>qahist=&lt;file&gt;</dt> 
<dd>Quality accuracy histogram of error rates versus quality score.</dd> 
<dt>indelhist=&lt;file&gt;</dt> 
<dd>Indel length histogram.</dd> 
<dt>mhist=&lt;file&gt;</dt> 
<dd>Histogram of match, sub, del, and ins rates by read location.</dd> 
<dt>gchist=&lt;file&gt;</dt> 
<dd>Read GC content histogram.</dd> 
<dt>gcbins=100</dt> 
<dd>Number gchist bins. Set to 'auto' to use read length.</dd> 
<dt>gcpairs=t</dt> 
<dd>Use average GC of paired reads.</dd> 
<dt>idhist=&lt;file&gt;</dt> 
<dd>Histogram of read count versus percent identity.</dd> 
<dt>idbins=100</dt> 
<dd>Number idhist bins. Set to 'auto' to use read length.</dd> 
<dt>statsfile=stderr</dt> 
<dd>Mapping statistics are printed here.</dd>
</dl> <h3>Coverage output parameters (these may reduce speed and use more RAM):</h3>
<dl> 
<dt>covstats=&lt;file&gt;</dt> 
<dd>Per-scaffold coverage info.</dd> 
<dt>rpkm=&lt;file&gt;</dt> 
<dd>Per-scaffold RPKM/FPKM counts.</dd> 
<dt>covhist=&lt;file&gt;</dt> 
<dd>Histogram of # occurrences of each depth level.</dd> 
<dt>basecov=&lt;file&gt;</dt> 
<dd>Coverage per base location.</dd> 
<dt>bincov=&lt;file&gt;</dt> 
<dd>Print binned coverage per location (one line per X bases).</dd> 
<dt>covbinsize=1000</dt> 
<dd>Set the binsize for binned coverage output.</dd> 
<dt>nzo=t</dt> 
<dd>Only print scaffolds with nonzero coverage.</dd> 
<dt>twocolumn=f</dt> 
<dd>Change to true to print only ID and Avg_fold instead of all 6 columns to the 'out=' file.</dd> 
<dt>32bit=f</dt> 
<dd>Set to true if you need per-base coverage over 64k.</dd> 
<dt>strandedcov=f</dt> 
<dd>Track coverage for plus and minus strand independently.</dd> 
<dt>startcov=f</dt> 
<dd>Only track start positions of reads.</dd> 
<dt>secondarycov=t</dt> 
<dd>Include coverage of secondary alignments.</dd> 
<dt>physcov=f</dt> 
<dd>Calculate physical coverage for paired reads. This includes the unsequenced bases.</dd> 
<dt>delcoverage=t</dt> 
<dd>(delcov) Count bases covered by deletions as covered. True is faster than false.</dd> 
<dt>covk=0</dt> 
<dd>If positive, calculate kmer coverage statistics.</dd>
</dl> <h3>Java Parameters:</h3>
<dl> 
<dt><b>-Xmx</b></dt> 
<dd>This will set Java's memory usage, overriding autodetection. <b>-Xmx20g</b> will specify 20 gigs of RAM, and <b>-Xmx800m</b> will specify 800 megs. The max is typically 85% of physical memory. The human genome requires around 24g, or 12g with the 'usemodulo' flag. The index uses roughly 6 bytes per reference base.</dd> 
<dt><b>-eoom</b></dt> 
<dd>This flag will cause the process to exit if an out-of-memory exception occurs. Requires Java 8u92+.</dd> 
<dt><b>-da</b></dt> 
<dd>Disable assertions.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Please read bbmap/docs/guides/BBMapGuide.txt for more information.</p> <h2>AUTHOR</h2>
<p>Written by Brian Bushnell, from Dec. 2010 - present</p>
<p>Please contact Brian Bushnell at bbushnell@lbl.gov if you encounter any problems, or post at: http://seqanswers.com/forums/showthread.php?t=41057</p>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
