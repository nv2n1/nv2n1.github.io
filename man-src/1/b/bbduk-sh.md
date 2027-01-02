---
title: "bbduk.sh(1)"
name: "bbduk-sh"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bbduk-sh/"
description: "bbduk.sh – Filters, trims, or masks reads with kmer matches to an artifact/contaminant file"
---

<p>bbduk.sh – Filters, trims, or masks reads with kmer matches to an artifact/contaminant file</p> <h2>SYNOPSIS</h2>
<pre><code>bbduk.sh in=&lt;input file&gt; out=&lt;output file&gt; ref=&lt;contaminant files&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Compares reads to the kmers in a reference dataset, optionally allowing an edit distance. Splits the reads into two outputs - those that match the reference, and those that don't. Can also trim (remove) the matching parts of the reads rather than binning the reads. Please read bbmap/docs/guides/BBDukGuide.txt for more information.</p>
<p>Input may be stdin or a fasta or fastq file, compressed or uncompressed. If you pipe via stdin/stdout, please include the file type; e.g. for gzipped fasta input, set in=stdin.fa.gz</p> <h2>OPTIONS</h2> <h3>Input parameters</h3>
<dl> 
<dt>in=&lt;file&gt;</dt> 
<dd>Main input. in=stdin.fq will pipe from stdin.</dd> 
<dt>in2=&lt;file&gt;</dt> 
<dd>Input for 2nd read of pairs in a different file.</dd> 
<dt>ref=&lt;file,file&gt;</dt> 
<dd>Comma-delimited list of reference files.</dd>
<dd>In addition to filenames, you may also use the keywords: adapters, artifacts, phix, lambda, pjet, mtst, kapa</dd></dl>
<dl> 
<dt>literal=&lt;seq,seq&gt;</dt> 
<dd>Comma-delimited list of literal reference sequences. Polymers are also allowed with the 'poly' prefix; for example, 'literal=ATGGT,polyGC' will add both ATGGT and GCGCGCGCGCGCGCGCGCGCGCGCGCGCGCGCGCGC - 32+ of them, enough replicates to ensure that all kmers are present.</dd> 
<dt>touppercase=f</dt> 
<dd>(tuc) Change all bases upper-case.</dd> 
<dt>interleaved=auto</dt> 
<dd>(int) t/f overrides interleaved autodetection. Must be set mainually when streaming fastq input.</dd> 
<dt>qin=auto</dt> 
<dd>Input quality offset: 33 (Sanger), 64, or auto.</dd> 
<dt>reads=-1</dt> 
<dd>If positive, quit after processing X reads or pairs.</dd> 
<dt>copyundefined=f</dt> 
<dd>(cu) Process non-AGCT IUPAC reference bases by making all possible unambiguous copies. Intended for short motifs or adapter barcodes, as time/memory use is exponential.</dd> 
<dt>samplerate=1</dt> 
<dd>Set lower to only process a fraction of input reads.</dd> 
<dt>samref=&lt;file&gt;</dt> 
<dd>Optional reference fasta for processing sam files.</dd>
</dl> <h3>Output parameters</h3>
<dl> 
<dt>out=&lt;file&gt;</dt> 
<dd>(outnonmatch) Write reads here that do not contain kmers matching the database. 'out=stdout.fq' will pipe to standard out.</dd> 
<dt>out2=&lt;file&gt;</dt> 
<dd>(outnonmatch2) Use this to write 2nd read of pairs to a different file.</dd> 
<dt>outm=&lt;file&gt;</dt> 
<dd>(outmatch) Write reads here that fail filters. In default kfilter mode, this means any read with a matching kmer. In any mode, it also includes reads that fail filters such as minlength, mingc, maxgc, entropy, etc. In other words, it includes all reads that do not go to 'out'.</dd> 
<dt>outm2=&lt;file&gt;</dt> 
<dd>(outmatch2) Use this to write 2nd read of pairs to a different file.</dd> 
<dt>outs=&lt;file&gt;</dt> 
<dd>(outsingle) Use this to write singleton reads whose mate was trimmed shorter than minlen.</dd> 
<dt>stats=&lt;file&gt;</dt> 
<dd>Write statistics about which contamininants were detected.</dd> 
<dt>refstats=&lt;file&gt;</dt> 
<dd>Write statistics on a per-reference-file basis.</dd> 
<dt>rpkm=&lt;file&gt;</dt> 
<dd>Write RPKM for each reference sequence (for RNA-seq).</dd> 
<dt>dump=&lt;file&gt;</dt> 
<dd>Dump kmer tables to a file, in fasta format.</dd> 
<dt>duk=&lt;file&gt;</dt> 
<dd>Write statistics in duk's format. *DEPRECATED*</dd> 
<dt>nzo=t</dt> 
<dd>Only write statistics about ref sequences with nonzero hits.</dd> 
<dt>overwrite=t</dt> 
<dd>(ow) Grant permission to overwrite files.</dd> 
<dt>showspeed=t</dt> 
<dd>(ss) 'f' suppresses display of processing speed.</dd> 
<dt>ziplevel=2</dt> 
<dd>(zl) Compression level; 1 (min) through 9 (max).</dd> 
<dt>fastawrap=70</dt> 
<dd>Length of lines in fasta output.</dd> 
<dt>qout=auto</dt> 
<dd>Output quality offset: 33 (Sanger), 64, or auto.</dd> 
<dt>statscolumns=3</dt> 
<dd>(cols) Number of columns for stats output, 3 or 5. 5 includes base counts.</dd> 
<dt>rename=f</dt> 
<dd>Rename reads to indicate which sequences they matched.</dd> 
<dt>refnames=f</dt> 
<dd>Use names of reference files rather than scaffold IDs.</dd> 
<dt>trd=f</dt> 
<dd>Truncate read and ref names at the first whitespace.</dd> 
<dt>ordered=f</dt> 
<dd>Set to true to output reads in same order as input.</dd> 
<dt>maxbasesout=-1</dt> 
<dd>If positive, quit after writing approximately this many bases to out (outu/outnonmatch).</dd> 
<dt>maxbasesoutm=-1</dt> 
<dd>If positive, quit after writing approximately this many bases to outm (outmatch).</dd> 
<dt>json=f</dt> 
<dd>Print to screen in json format.</dd>
</dl> <h3>Histogram output parameters</h3>
<dl> 
<dt>bhist=&lt;file&gt;</dt> 
<dd>Base composition histogram by position.</dd> 
<dt>qhist=&lt;file&gt;</dt> 
<dd>Quality histogram by position.</dd> 
<dt>qchist=&lt;file&gt;</dt> 
<dd>Count of bases with each quality value.</dd> 
<dt>aqhist=&lt;file&gt;</dt> 
<dd>Histogram of average read quality.</dd> 
<dt>bqhist=&lt;file&gt;</dt> 
<dd>Quality histogram designed for box plots.</dd> 
<dt>lhist=&lt;file&gt;</dt> 
<dd>Read length histogram.</dd> 
<dt>phist=&lt;file&gt;</dt> 
<dd>Polymer length histogram.</dd> 
<dt>gchist=&lt;file&gt;</dt> 
<dd>Read GC content histogram.</dd> 
<dt>enthist=&lt;file&gt;</dt> 
<dd>Read entropy histogram.</dd> 
<dt>ihist=&lt;file&gt;</dt> 
<dd>Insert size histogram, for paired reads in mapped sam.</dd> 
<dt>gcbins=100</dt> 
<dd>Number gchist bins. Set to 'auto' to use read length.</dd> 
<dt>maxhistlen=6000</dt> 
<dd>Set an upper bound for histogram lengths; higher uses more memory. The default is 6000 for some histograms and 80000 for others.</dd>
</dl> <h3>Histograms for mapped sam/bam files only</h3>
<dl> 
<dt>histbefore=t</dt> 
<dd>Calculate histograms from reads before processing.</dd> 
<dt>ehist=&lt;file&gt;</dt> 
<dd>Errors-per-read histogram.</dd> 
<dt>qahist=&lt;file&gt;</dt> 
<dd>Quality accuracy histogram of error rates versus quality score.</dd> 
<dt>indelhist=&lt;file&gt;</dt> 
<dd>Indel length histogram.</dd> 
<dt>mhist=&lt;file&gt;</dt> 
<dd>Histogram of match, sub, del, and ins rates by position.</dd> 
<dt>idhist=&lt;file&gt;</dt> 
<dd>Histogram of read count versus percent identity.</dd> 
<dt>idbins=100</dt> 
<dd>Number idhist bins. Set to 'auto' to use read length.</dd> 
<dt>varfile=&lt;file&gt;</dt> 
<dd>Ignore substitution errors listed in this file when calculating error rates. Can be generated with CallVariants.</dd> 
<dt>vcf=&lt;file&gt;</dt> 
<dd>Ignore substitution errors listed in this VCF file when calculating error rates.</dd> 
<dt>ignorevcfindels=t</dt> 
<dd>Also ignore indels listed in the VCF.</dd>
</dl> <h3>Processing parameters</h3>
<dl> 
<dt>k=27</dt> 
<dd>Kmer length used for finding contaminants. Contaminants shorter than k will not be found. k must be at least 1.</dd> 
<dt>rcomp=t</dt> 
<dd>Look for reverse-complements of kmers in addition to forward kmers.</dd> 
<dt>maskmiddle=t</dt> 
<dd>(mm) Treat the middle base of a kmer as a wildcard, to increase sensitivity in the presence of errors. This may also be set to a number, e.g. mm=3, to mask that many bp. The default mm=t corresponds to mm=1 for odd-length kmers and mm=2 for even-length kmers (as of v39.04), while mm=f is always equivalent to mm=0.</dd> 
<dt>minkmerhits=1</dt> 
<dd>(mkh) Reads need at least this many matching kmers to be considered as matching the reference.</dd> 
<dt>minkmerfraction=0.0</dt> 
<dd>(mkf) A reads needs at least this fraction of its total kmers to hit a ref, in order to be considered a match. If this and minkmerhits are set, the greater is used.</dd> 
<dt>mincovfraction=0.0</dt> 
<dd>(mcf) A reads needs at least this fraction of its total bases to be covered by ref kmers to be considered a match. If specified, mcf overrides mkh and mkf.</dd> 
<dt>hammingdistance=0</dt> 
<dd>(hdist) Maximum Hamming distance for ref kmers (subs only). Memory use is proportional to (3*K)^hdist.</dd> 
<dt>qhdist=0</dt> 
<dd>Hamming distance for query kmers; impacts speed, not memory.</dd> 
<dt>editdistance=0</dt> 
<dd>(edist) Maximum edit distance from ref kmers (subs and indels).</dd>
<dd>Memory use is proportional to (8*K)^edist.</dd></dl>
<dl> 
<dt>hammingdistance2=0</dt> 
<dd>(hdist2) Sets hdist for short kmers, when using mink.</dd> 
<dt>qhdist2=0</dt> 
<dd>Sets qhdist for short kmers, when using mink.</dd> 
<dt>editdistance2=0</dt> 
<dd>(edist2) Sets edist for short kmers, when using mink.</dd> 
<dt>forbidn=f</dt> 
<dd>(fn) Forbids matching of read kmers containing N. By default, these will match a reference 'A' if hdist&gt;0 or edist&gt;0, to increase sensitivity.</dd> 
<dt>removeifeitherbad=t</dt> 
<dd>(rieb) Paired reads get sent to 'outmatch' if either is match (or either is trimmed shorter than minlen). Set to false to require both.</dd> 
<dt>trimfailures=f</dt> 
<dd>Instead of discarding failed reads, trim them to 1bp.</dd>
<dd>This makes the statistics a bit odd.</dd></dl>
<dl> 
<dt>findbestmatch=f</dt> 
<dd>(fbm) If multiple matches, associate read with sequence sharing most kmers. Reduces speed.</dd> 
<dt>skipr1=f</dt> 
<dd>Don't do kmer-based operations on read 1.</dd> 
<dt>skipr2=f</dt> 
<dd>Don't do kmer-based operations on read 2.</dd> 
<dt>ecco=f</dt> 
<dd>For overlapping paired reads only. Performs errorcorrection with BBMerge prior to kmer operations.</dd> 
<dt>recalibrate=f</dt> 
<dd>(recal) Recalibrate quality scores. Requires calibration matrices generated by CalcTrueQuality.</dd> 
<dt>sam=&lt;file,file&gt;</dt> 
<dd>If recalibration is desired, and matrices have not already been generated, BBDuk will create them from the sam file.</dd> 
<dt>amino=f</dt> 
<dd>Run in amino acid mode. Some features have not been tested, but kmer-matching works fine. Maximum k is 12.</dd>
</dl> <h3>Speed and Memory parameters</h3>
<dl> 
<dt>threads=auto</dt> 
<dd>(t) Set number of threads to use; default is number of logical processors.</dd> 
<dt>prealloc=f</dt> 
<dd>Preallocate memory in table. Allows faster table loading and more efficient memory usage, for a large reference.</dd> 
<dt>monitor=f</dt> 
<dd>Kill this process if it crashes. monitor=600,0.01 would kill after 600 seconds under 1% usage.</dd> 
<dt>minrskip=1</dt> 
<dd>(mns) Force minimal skip interval when indexing reference kmers.</dd>
<dd>1 means use all, 2 means use every other kmer, etc.</dd></dl>
<dl> 
<dt>maxrskip=1</dt> 
<dd>(mxs) Restrict maximal skip interval when indexing reference kmers. Normally all are used for scaffolds&lt;100kb, but with longer scaffolds, up to maxrskip-1 are skipped.</dd> 
<dt>rskip=</dt> 
<dd>Set both minrskip and maxrskip to the same value.</dd>
<dd>If not set, rskip will vary based on sequence length.</dd></dl>
<dl> 
<dt>qskip=1</dt> 
<dd>Skip query kmers to increase speed. 1 means use all.</dd> 
<dt>speed=0</dt> 
<dd>Ignore this fraction of kmer space (0-15 out of 16) in both reads and reference. Increases speed and reduces memory.</dd>
<dd>Note: Do not use more than one of 'speed', 'qskip', and 'rskip'.</dd></dl> <h3>Trimming/Filtering/Masking parameters</h3>
<p>Note - if ktrim, kmask, and ksplit are unset, the default behavior is kfilter. All kmer processing modes are mutually exclusive. Reads only get sent to 'outm' purely based on kmer matches in kfilter mode.</p>
<dl> 
<dt>ktrim=f</dt> 
<dd>Trim reads to remove bases matching reference kmers, plus all bases to the left or right.</dd>
<dd>Values:</dd> 
 
<dd>f (don't trim),</dd> 
 
<dd>r (trim to the right),</dd> 
 
<dd>l (trim to the left)</dd></dl>
<dl> 
<dt>ktrimtips=0</dt> 
<dd>Set this to a positive number to perform ktrim on both ends, examining only the outermost X bases.</dd> 
<dt>kmask=</dt> 
<dd>Replace bases matching ref kmers with another symbol.</dd> 
<dt>Allows any non-whitespace character, and processes short</dt> 
<dd>kmers on both ends if mink is set. 'kmask=lc' will convert masked bases to lowercase.</dd> 
<dt>maskfullycovered=f</dt> 
<dd>(mfc) Only mask bases that are fully covered by kmers.</dd> 
<dt>ksplit=f</dt> 
<dd>For single-ended reads only. Reads will be split into</dd> 
<dt>pairs around the kmer.</dt> 
<dd>If the kmer is at the end of the</dd> 
<dt>read, it will be trimmed instead.</dt> 
<dd>Singletons will go to</dd> 
<dt>out, and pairs will go to outm.</dt> 
<dd>Do not use ksplit with other operations such as quality-trimming or filtering.</dd> 
<dt>mink=0</dt> 
<dd>Look for shorter kmers at read tips down to this length,</dd> 
<dt>when k-trimming or masking.</dt> 
<dd>0 means disabled. Enabling this will disable maskmiddle.</dd> 
<dt>qtrim=f</dt> 
<dd>Trim read ends to remove bases with quality below trimq.</dd> 
<dt>Performed AFTER looking for kmers.</dt> 
<dd>Values:</dd> 
<dt>rl (trim both ends),</dt> 
<dd>f (neither end), r (right end only), l (left end only), w (sliding window).</dd> 
<dt>trimq=6</dt> 
<dd>Regions with average quality BELOW this will be trimmed, if qtrim is set to something other than f. Can be a floating-point number like 7.3.</dd> 
<dt>quantize</dt> 
<dd>Bin quality scores to reduce file size. quantize=2 will eliminate all odd quality scores, while quantize=0,10,37 will only allow qualty scores of 0, 10, or 37.</dd> 
<dt>trimclip=f</dt> 
<dd>Trim soft-clipped bases from sam files.</dd> 
<dt>minlength=10</dt> 
<dd>(ml) Reads shorter than this after trimming will be discarded. Pairs will be discarded if both are shorter.</dd> 
<dt>mlf=0</dt> 
<dd>(minlengthfraction) Reads shorter than this fraction of original length after trimming will be discarded.</dd> 
<dt>maxlength=</dt> 
<dd>Reads longer than this after trimming will be discarded.</dd> 
<dt>minavgquality=0</dt> 
<dd>(maq) Reads with average quality (after trimming) below this will be discarded.</dd> 
<dt>maqb=0</dt> 
<dd>If positive, calculate maq from this many initial bases.</dd> 
<dt>minbasequality=0</dt> 
<dd>(mbq) Reads with any base below this quality (after trimming) will be discarded.</dd> 
<dt>maxns=-1</dt> 
<dd>If non-negative, reads with more Ns than this (after trimming) will be discarded.</dd> 
<dt>mcb=0</dt> 
<dd>(minconsecutivebases) Discard reads without at least this many consecutive called bases.</dd> 
<dt>ottm=f</dt> 
<dd>(outputtrimmedtomatch) Output reads trimmed to shorter than minlength to outm rather than discarding.</dd> 
<dt>tp=0</dt> 
<dd>(trimpad) Trim this much extra around matching kmers.</dd> 
<dt>tbo=f</dt> 
<dd>(trimbyoverlap) Trim adapters based on where paired reads overlap.</dd> 
<dt>strictoverlap=t</dt> 
<dd>Adjust sensitivity for trimbyoverlap mode.</dd> 
<dt>minoverlap=14</dt> 
<dd>Require this many bases of overlap for detection.</dd> 
<dt>mininsert=40</dt> 
<dd>Require insert size of at least this for overlap. Should be reduced to 16 for small RNA sequencing.</dd> 
<dt>tpe=f</dt> 
<dd>(trimpairsevenly) When kmer right-trimming, trim both reads to the minimum length of either.</dd> 
<dt>forcetrimleft=0</dt> 
<dd>(ftl) If positive, trim bases to the left of this position (exclusive, 0-based).</dd> 
<dt>forcetrimright=0</dt> 
<dd>(ftr) If positive, trim bases to the right of this position (exclusive, 0-based).</dd> 
<dt>forcetrimright2=0</dt> 
<dd>(ftr2) If positive, trim this many bases on the right end.</dd> 
<dt>forcetrimmod=0</dt> 
<dd>(ftm) If positive, right-trim length to be equal to zero, modulo this number.</dd> 
<dt>restrictleft=0</dt> 
<dd>If positive, only look for kmer matches in the leftmost X bases.</dd> 
<dt>restrictright=0</dt> 
<dd>If positive, only look for kmer matches in the rightmost X bases.</dd>
<dd>NOTE: restrictleft and restrictright are mutually exclusive. If trimming both ends is desired, use ktrimtips.</dd></dl>
<dl> 
<dt>mingc=0</dt> 
<dd>Discard reads with GC content below this.</dd> 
<dt>maxgc=1</dt> 
<dd>Discard reads with GC content above this.</dd> 
<dt>gcpairs=t</dt> 
<dd>Use average GC of paired reads. Also affects gchist.</dd> 
<dt>tossjunk=f</dt> 
<dd>Discard reads with invalid characters as bases.</dd> 
<dt>swift=f</dt> 
<dd>Trim Swift sequences: Trailing C/T/N R1, leading G/A/N R2.</dd>
</dl> <h3>Header-parsing parameters - these require Illumina headers</h3>
<dl> 
<dt>chastityfilter=f</dt> 
<dd>(cf) Discard reads with id containing ' 1:Y:' or ' 2:Y:'.</dd> 
<dt>barcodefilter=f</dt> 
<dd>Remove reads with unexpected barcodes if barcodes is set, <p>or barcodes containing 'N' otherwise. A barcode must be the last part of the read header.</p> </dd>
<dd>Values:</dd> 
 
<dd>t: Remove reads with bad barcodes.</dd> 
 
<dd>f: Ignore barcodes.</dd> 
 
<dd>crash: Crash upon encountering bad barcodes.</dd></dl>
<dl> 
<dt>barcodes=</dt> 
<dd>Comma-delimited list of barcodes or files of barcodes.</dd> 
<dt>xmin=-1</dt> 
<dd>If positive, discard reads with a lesser X coordinate.</dd> 
<dt>ymin=-1</dt> 
<dd>If positive, discard reads with a lesser Y coordinate.</dd> 
<dt>xmax=-1</dt> 
<dd>If positive, discard reads with a greater X coordinate.</dd> 
<dt>ymax=-1</dt> 
<dd>If positive, discard reads with a greater Y coordinate.</dd>
</dl> <h3>Polymer trimming</h3>
<dl> 
<dt>trimpolya=0</dt> 
<dd>If greater than 0, trim poly-A or poly-T tails of at least this length on either end of reads.</dd> 
<dt>trimpolygleft=0</dt> 
<dd>If greater than 0, trim poly-G prefixes of at least this length on the left end of reads. Does not trim poly-C.</dd> 
<dt>trimpolygright=0</dt> 
<dd>If greater than 0, trim poly-G tails of at least this length on the right end of reads. Does not trim poly-C.</dd> 
<dt>trimpolyg=0</dt> 
<dd>This sets both left and right at once.</dd> 
<dt>filterpolyg=0</dt> 
<dd>If greater than 0, remove reads with a poly-G prefix of at least this length (on the left).</dd>
<dd>Note: there are also equivalent poly-C flags.</dd></dl> <h3>Polymer tracking</h3>
<dl> 
<dt>pratio=base,base</dt> 
<dd>'pratio=G,C' will print the ratio of G to C polymers.</dd> 
<dt>plen=20</dt> 
<dd>Length of homopolymers to count.</dd>
</dl> <h3>Entropy/Complexity parameters</h3>
<dl> 
<dt>entropy=-1</dt> 
<dd>Set between 0 and 1 to filter reads with entropy below that value. Higher is more stringent.</dd> 
<dt>entropywindow=50</dt> 
<dd>Calculate entropy using a sliding window of this length.</dd> 
<dt>entropyk=5</dt> 
<dd>Calculate entropy using kmers of this length.</dd> 
<dt>minbasefrequency=0</dt> 
<dd>Discard reads with a minimum base frequency below this.</dd> 
<dt>entropytrim=f</dt> 
<dd>Values:</dd>
<dd>f: (false) Do not entropy-trim.</dd> 
 
<dd>r: (right) Trim low entropy on the right end only.</dd> 
 
<dd>l: (left) Trim low entropy on the left end only.</dd> 
 
<dd>rl: (both) Trim low entropy on both ends.</dd></dl>
<dl> 
<dt>entropymask=f</dt> 
<dd>Values:</dd>
<dd>f: (filter) Discard low-entropy sequences.</dd> 
 
<dd>t: (true) Mask low-entropy parts of sequences with N.</dd> 
 
<dd>lc: Change low-entropy parts of sequences to lowercase.</dd></dl>
<dl> 
<dt>entropymark=f</dt> 
<dd>Mark each base with its entropy value. This is on a scale of 0-41 and is reported as quality scores, so the output should be fastq or fasta+qual.</dd>
</dl>
<p>NOTE: If set, entropytrim overrides entropymask.</p> <h3>Cardinality estimation</h3>
<dl> 
<dt>cardinality=f</dt> 
<dd>(loglog) Count unique kmers using the LogLog algorithm.</dd> 
<dt>cardinalityout=f</dt> 
<dd>(loglogout) Count unique kmers in output reads.</dd> 
<dt>loglogk=31</dt> 
<dd>Use this kmer length for counting.</dd> 
<dt>loglogbuckets=2048</dt> 
<dd>Use this many buckets for counting.</dd> 
<dt>khist=&lt;file&gt;</dt> 
<dd>Kmer frequency histogram; plots number of kmers versus kmer depth. This is approximate.</dd> 
<dt>khistout=&lt;file&gt;</dt> 
<dd>Kmer frequency histogram for output reads.</dd>
</dl> <h3>Side Channel</h3>
<dl> 
<dt>sideout=&lt;file&gt;</dt> 
<dd>Output for aligned reads.</dd> 
<dt>sideref=phix</dt> 
<dd>Reference for side-channel alignment; must be a single sequence and virtually repeat-free at selected k.</dd> 
<dt>sidek1=17</dt> 
<dd>Kmer length for seeding alignment to reference.</dd> 
<dt>sidek2=13</dt> 
<dd>Kmer length for seeding alignment of unaligned reads with an aligned mate.</dd> 
<dt>sideminid1=0.66</dt> 
<dd>Minimum identity to accept individual alignments.</dd> 
<dt>sideminid2=0.58</dt> 
<dd>Minimum identity for aligning reads with aligned mates.</dd> 
<dt>sidemm1=1</dt> 
<dd>Middle mask length for sidek1.</dd> 
<dt>sidemm2=1</dt> 
<dd>Middle mask length for sidek2.</dd>
</dl>
<p>Note: The side channel is a special additional output that allows alignment to a secondary reference while also doing trimming. Alignment does not affect whether reads go to the normal outputs (out, outm). The main purpose is to simplify pipelines that need trimmed, aligned phiX reads for recalibration.</p> <h3>Java Parameters</h3>
<dl> 
<dt><b>-Xmx</b></dt> 
<dd>This will set Java's memory usage, overriding autodetection.</dd>
<dd><b>-Xmx20g</b> will specify 20 gigs of RAM, and <b>-Xmx200m</b> will specify 200 megs. The max is typically 85% of physical memory.</dd></dl>
<dl> 
<dt><b>-eoom</b></dt> 
<dd>This flag will cause the process to exit if an out-of-memory exception occurs. Requires Java 8u92+.</dd> 
<dt><b>-da</b></dt> 
<dd>Disable assertions.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Brian Bushnell, Last modified October 9, 2024 Please contact Brian Bushnell at bbushnell@lbl.gov if you encounter any problems.</p>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
