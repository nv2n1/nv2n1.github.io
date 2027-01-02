---
title: "reformat.sh(1)"
name: "reformat-sh"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reformat-sh/"
description: "reformat.sh – Reformats reads between fasta/fastq/scarf/fasta+qual/sam, interleaved/paired, and ASCII-33/64"
---

<p>reformat.sh – Reformats reads between fasta/fastq/scarf/fasta+qual/sam, interleaved/paired, and ASCII-33/64</p> <h2>SYNOPSIS</h2>
<pre><code>reformat.sh in=&lt;file&gt; in2=&lt;file2&gt; out=&lt;outfile&gt; out2=&lt;outfile2&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Reformats reads to change ASCII quality encoding, interleaving, file format, or compression format. Optionally performs additional functions such as quality trimming, subsetting, and subsampling. Supports fastq, fasta, fasta+qual, scarf, oneline, sam, bam, gzip, bz2. Please read bbmap/docs/guides/ReformatGuide.txt for more information.</p>
<p>in2 and out2 are for paired reads and are optional. If input is paired and there is only one output file, it will be written interleaved.</p> <h2>OPTIONS</h2> <h3>Parameters and their defaults:</h3>
<dl> 
<dt>ow=f</dt> 
<dd>(overwrite) Overwrites files that already exist.</dd> 
<dt>app=f</dt> 
<dd>(append) Append to files that already exist.</dd> 
<dt>zl=4</dt> 
<dd>(ziplevel) Set compression level, 1 (low) to 9 (max).</dd> 
<dt>int=f</dt> 
<dd>(interleaved) Determines whether INPUT file is considered interleaved.</dd> 
<dt>fastawrap=70</dt> 
<dd>Length of lines in fasta output.</dd> 
<dt>fastareadlen=0</dt> 
<dd>Set to a non-zero number to break fasta files into reads of at most this length.</dd> 
<dt>fastaminlen=1</dt> 
<dd>Ignore fasta reads shorter than this.</dd> 
<dt>qin=auto</dt> 
<dd>ASCII offset for input quality. May be 33 (Sanger), 64 (Illumina), or auto.</dd> 
<dt>qout=auto</dt> 
<dd>ASCII offset for output quality. May be 33 (Sanger), 64 (Illumina), or auto (same as input).</dd> 
<dt>qfake=30</dt> 
<dd>Quality value used for fasta to fastq reformatting.</dd> 
<dt>qfin=&lt;.qual file&gt;</dt> 
<dd>Read qualities from this qual file, for the reads coming from 'in=&lt;fasta file&gt;'</dd> 
<dt>qfin2=&lt;.qual file&gt;</dt> 
<dd>Read qualities from this qual file, for the reads coming from 'in2=&lt;fasta file&gt;'</dd> 
<dt>qfout=&lt;.qual file&gt;</dt> 
<dd>Write qualities from this qual file, for the reads going to 'out=&lt;fasta file&gt;'</dd> 
<dt>qfout2=&lt;.qual file&gt;</dt> 
<dd>Write qualities from this qual file, for the reads coming from 'out2=&lt;fasta file&gt;'</dd> 
<dt>outsingle=&lt;file&gt;</dt> 
<dd>(outs) If a read is longer than minlength and its mate is shorter, the longer one goes here.</dd> 
<dt>deleteinput=f</dt> 
<dd>Delete input upon successful completion.</dd> 
<dt>ref=&lt;file&gt;</dt> 
<dd>Optional reference fasta for sam processing.</dd>
</dl> <h3>Processing Parameters</h3>
<dl> 
<dt>verifypaired=f</dt> 
<dd>(vpair) When true, checks reads to see if the names look paired. Prints an error message if not.</dd> 
<dt>verifyinterleaved=f</dt> 
<dd>(vint) sets 'vpair' to true and 'interleaved' to true.</dd> 
<dt>allowidenticalnames=f</dt> 
<dd>(ain) When verifying pair names, allows identical names, instead of requiring <i>/1</i> and <i>/2</i> or 1: and 2:</dd> 
<dt>tossbrokenreads=f</dt> 
<dd>(tbr) Discard reads that have different numbers of bases and qualities. By default this will be detected and cause a crash.</dd> 
<dt>ignorebadquality=f</dt> 
<dd>(ibq) Fix out-of-range quality values instead of crashing with a warning.</dd> 
<dt>addslash=f</dt> 
<dd>Append ' /1' and ' /2' to read names, if not already present. Please include the flag 'int=t' if the reads are interleaved.</dd> 
<dt>spaceslash=t</dt> 
<dd>Put a space before the slash in addslash mode.</dd> 
<dt>addcolon=f</dt> 
<dd>Append ' 1:' and ' 2:' to read names, if not already present. Please include the flag 'int=t' if the reads are interleaved.</dd> 
<dt>underscore=f</dt> 
<dd>Change whitespace in read names to underscores.</dd> 
<dt>rcomp=f</dt> 
<dd>(rc) Reverse-complement reads.</dd> 
<dt>rcompmate=f</dt> 
<dd>(rcm) Reverse-complement read 2 only.</dd> 
<dt>comp=f</dt> 
<dd>(complement) Reverse-complement reads.</dd> 
<dt>changequality=t</dt> 
<dd>(cq) N bases always get a quality of 0 and ACGT bases get a min quality of 2.</dd> 
<dt>quantize=f</dt> 
<dd>Quantize qualities to a subset of values like NextSeq. Can also be used with comma-delimited list, like quantize=0,8,13,22,27,32,37</dd> 
<dt>tuc=f</dt> 
<dd>(touppercase) Change lowercase letters in reads to uppercase.</dd> 
<dt>uniquenames=f</dt> 
<dd>Make duplicate names unique by appending _&lt;number&gt;.</dd> 
<dt>remap=</dt> 
<dd>A set of pairs: remap=CTGN will transform C&gt;T and G&gt;N.</dd>
<dd>Use remap1 and remap2 to specify read 1 or 2.</dd></dl>
<dl> 
<dt>iupacToN=f</dt> 
<dd>(itn) Convert non-ACGTN symbols to N.</dd> 
<dt>monitor=f</dt> 
<dd>Kill this process if it crashes. monitor=600,0.01 would kill after 600 seconds under 1% usage.</dd> 
<dt>crashjunk=t</dt> 
<dd>Crash when encountering reads with invalid bases.</dd> 
<dt>tossjunk=f</dt> 
<dd>Discard reads with invalid characters as bases.</dd> 
<dt>fixjunk=f</dt> 
<dd>Convert invalid bases to N (or X for amino acids).</dd> 
<dt>dotdashxton=f</dt> 
<dd>Specifically convert . - and X to N (or X for amino acids). fixheaders=f Convert nonstandard header characters to standard ASCII.</dd> 
<dt>recalibrate=f</dt> 
<dd>(recal) Recalibrate quality scores. Must first generate matrices with CalcTrueQuality.</dd> 
<dt>maxcalledquality=41</dt> 
<dd>Quality scores capped at this upper bound.</dd> 
<dt>mincalledquality=2</dt> 
<dd>Quality scores of ACGT bases will be capped at lower bound.</dd> 
<dt>trimreaddescription=f</dt> 
<dd>(trd) Trim the names of reads after the first whitespace.</dd> 
<dt>trimrname=f</dt> 
<dd>For sam/bam files, trim rname/rnext fields after the first space.</dd> 
<dt>fixheaders=f</dt> 
<dd>Replace characters in headers such as space, *, and | to make them valid file names.</dd> 
<dt>warnifnosequence=t</dt> 
<dd>For fasta, issue a warning if a sequenceless header is encountered.</dd> 
<dt>warnfirsttimeonly=t</dt> 
<dd>Issue a warning for only the first sequenceless header.</dd> 
<dt>utot=f</dt> 
<dd>Convert U to T (for RNA -&gt; DNA translation).</dd> 
<dt>padleft=0</dt> 
<dd>Pad the left end of sequences with this many symbols.</dd> 
<dt>padright=0</dt> 
<dd>Pad the right end of sequences with this many symbols.</dd> 
<dt>pad=0</dt> 
<dd>Set padleft and padright to the same value.</dd> 
<dt>padsymbol=N</dt> 
<dd>Symbol to use for padding.</dd>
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
<dt>gchist=&lt;file&gt;</dt> 
<dd>Read GC content histogram.</dd> 
<dt>gcbins=100</dt> 
<dd>Number gchist bins. Set to 'auto' to use read length.</dd> 
<dt>gcplot=f</dt> 
<dd>Add a graphical representation to the gchist.</dd> 
<dt>maxhistlen=6000</dt> 
<dd>Set an upper bound for histogram lengths; higher uses more memory.</dd>
<dd>The default is 6000 for some histograms and 80000 for others.</dd></dl> <h3>Histograms for sam files only (requires sam format 1.4 or higher):</h3>
<dl> 
<dt>ehist=&lt;file&gt;</dt> 
<dd>Errors-per-read histogram.</dd> 
<dt>qahist=&lt;file&gt;</dt> 
<dd>Quality accuracy histogram of error rates versus quality score.</dd> 
<dt>indelhist=&lt;file&gt;</dt> 
<dd>Indel length histogram.</dd> 
<dt>mhist=&lt;file&gt;</dt> 
<dd>Histogram of match, sub, del, and ins rates by read location.</dd> 
<dt>ihist=&lt;file&gt;</dt> 
<dd>Insert size histograms. Requires paired reads in a sam file.</dd> 
<dt>idhist=&lt;file&gt;</dt> 
<dd>Histogram of read count versus percent identity.</dd> 
<dt>idbins=100</dt> 
<dd>Number idhist bins. Set to 'auto' to use read length.</dd>
</dl> <h3>Sampling parameters</h3>
<dl> 
<dt>reads=-1</dt> 
<dd>Set to a positive number to only process this many INPUT reads (or pairs), then quit.</dd> 
<dt>skipreads=-1</dt> 
<dd>Skip (discard) this many INPUT reads before processing the rest.</dd> 
<dt>samplerate=1</dt> 
<dd>Randomly output only this fraction of reads; 1 means sampling is disabled.</dd> 
<dt>sampleseed=-1</dt> 
<dd>Set to a positive number to use that prng seed for sampling (allowing deterministic sampling).</dd> 
<dt>samplereadstarget=0</dt> 
<dd>(srt) Exact number of OUTPUT reads (or pairs) desired.</dd> 
<dt>samplebasestarget=0</dt> 
<dd>(sbt) Exact number of OUTPUT bases desired.</dd>
<dd>Important: srt/sbt flags should not be used with stdin, samplerate, qtrim, minlength, or minavgquality.</dd></dl>
<dl> 
<dt>upsample=f</dt> 
<dd>Allow srt/sbt to upsample (duplicate reads) when the target is greater than input.</dd> 
<dt>prioritizelength=f</dt> 
<dd>If true, calculate a length threshold to reach the target, and retain all reads of at least that length (must set srt or sbt).</dd>
</dl> <h3>Trimming and filtering parameters</h3>
<dl> 
<dt>qtrim=f</dt> 
<dd>Trim read ends to remove bases with quality below trimq.</dd>
<dd>Values: t (trim both ends), f (neither end), r (right end only), l (left end only), w (sliding window).</dd></dl>
<dl> 
<dt>trimq=6</dt> 
<dd>Regions with average quality BELOW this will be trimmed. Can be a floating-point number like 7.3.</dd> 
<dt>minlength=0</dt> 
<dd>(ml) Reads shorter than this after trimming will be discarded. Pairs will be discarded only if both are shorter.</dd> 
<dt>mlf=0</dt> 
<dd>(mlf) Reads shorter than this fraction of original length after trimming will be discarded.</dd> 
<dt>maxlength=0</dt> 
<dd>If nonzero, reads longer than this after trimming will be discarded.</dd> 
<dt>breaklength=0</dt> 
<dd>If nonzero, reads longer than this will be broken into multiple reads of this length. Does not work for paired reads.</dd> 
<dt>requirebothbad=t</dt> 
<dd>(rbb) Only discard pairs if both reads are shorter than minlen.</dd> 
<dt>invertfilters=f</dt> 
<dd>(invert) Output failing reads instead of passing reads.</dd> 
<dt>minavgquality=0</dt> 
<dd>(maq) Reads with average quality (after trimming) below this will be discarded.</dd> 
<dt>maqb=0</dt> 
<dd>If positive, calculate maq from this many initial bases.</dd> 
<dt>chastityfilter=f</dt> 
<dd>(cf) Reads with names containing ' 1:Y:' or ' 2:Y:' will be discarded.</dd> 
<dt>barcodefilter=f</dt> 
<dd>Remove reads with unexpected barcodes if barcodes is set, or barcodes containing 'N' otherwise.</dd>
<dd>A barcode must be the last part of the read header.</dd></dl>
<dl> 
<dt>barcodes=</dt> 
<dd>Comma-delimited list of barcodes or files of barcodes.</dd> 
<dt>maxns=-1</dt> 
<dd>If 0 or greater, reads with more Ns than this (after trimming) will be discarded.</dd> 
<dt>minconsecutivebases=0</dt> 
<dd>(mcb) Discard reads without at least this many consecutive called bases.</dd> 
<dt>forcetrimleft=0</dt> 
<dd>(ftl) If nonzero, trim left bases of the read to this position (exclusive, 0-based).</dd> 
<dt>forcetrimright=-1</dt> 
<dd>(ftr) If nonnegative, trim right bases of the read after this position (exclusive, 0-based).</dd> 
<dt>forcetrimright2=0</dt> 
<dd>(ftr2) If positive, trim this many bases on the right end.</dd> 
<dt>forcetrimmod=5</dt> 
<dd>(ftm) If positive, trim length to be equal to zero modulo this number.</dd> 
<dt>mingc=0</dt> 
<dd>Discard reads with GC content below this.</dd> 
<dt>maxgc=1</dt> 
<dd>Discard reads with GC content above this.</dd> 
<dt>gcpairs=t</dt> 
<dd>Use average GC of paired reads.</dd>
<dd>Also affects gchist.</dd></dl> <h3>Tag-filtering parameters:</h3>
<dl> 
<dt>tag=</dt> 
<dd>Look for this tag in the header to filter by the next value. To filter reads with a header like 'foo,depth=5.5,bar' where you only want depths of at least 3, the necessary flags would be 'tag=depth= minvalue=3 delimiter=,'</dd> 
<dt>delimiter=</dt> 
<dd>Character after the end of the value, such as delimiter=X. Control and whitespace symbols may be spelled out, like delimiter=tab or delimiter=pipe. The tag may contain the delimiter. If the value is the last term in the header, the delimiter doesn't matter but is still required.</dd> 
<dt>minvalue=</dt> 
<dd>If set, only accept a numeric value of at least this.</dd> 
<dt>maxvalue=</dt> 
<dd>If set, only accept a numeric value of at most this.</dd> 
<dt>value=</dt> 
<dd>If set, only accept a string value of exactly this.</dd>
</dl> <h3>Illumina-specific parameters:</h3>
<dl> 
<dt>top=true</dt> 
<dd>Include reads from the top of the flowcell.</dd> 
<dt>bottom=true</dt> 
<dd>Include reads from the bottom of the flowcell.</dd>
</dl> <h3>Sam and bam processing options:</h3>
<dl> 
<dt>mappedonly=f</dt> 
<dd>Toss unmapped reads.</dd> 
<dt>unmappedonly=f</dt> 
<dd>Toss mapped reads.</dd> 
<dt>pairedonly=f</dt> 
<dd>Toss reads that are not mapped as proper pairs.</dd> 
<dt>unpairedonly=f</dt> 
<dd>Toss reads that are mapped as proper pairs.</dd> 
<dt>primaryonly=f</dt> 
<dd>Toss secondary alignments. Set this to true for sam to fastq conversion.</dd> 
<dt>minmapq=-1</dt> 
<dd>If non-negative, toss reads with mapq under this.</dd> 
<dt>maxmapq=-1</dt> 
<dd>If non-negative, toss reads with mapq over this.</dd> 
<dt>requiredbits=0</dt> 
<dd>(rbits) Toss sam lines with any of these flag bits unset. Similar to samtools <b>-f</b>.</dd> 
<dt>filterbits=0</dt> 
<dd>(fbits) Toss sam lines with any of these flag bits set. Similar to samtools <b>-F</b>.</dd> 
<dt>stoptag=f</dt> 
<dd>Set to true to write a tag indicating read stop location, prefixed by YS:i:</dd> 
<dt>sam=</dt> 
<dd>Set to 'sam=1.3' to convert '=' and 'X' cigar symbols (from sam 1.4+ format) to 'M'.</dd>
<dd>Set to 'sam=1.4' to convert 'M' to '=' and 'X' (sam=1.4 requires MD tags to be present, or ref to be specified).</dd></dl> <h3>Sam and bam alignment filtering options:</h3>
<p>These require = and X symbols in cigar strings, or MD tags, or a reference fasta. <b>-1</b> means disabled; to filter reads with any of a symbol type, set to 0.</p>
<dl> 
<dt>subfilter=-1</dt> 
<dd>Discard reads with more than this many substitutions.</dd> 
<dt>minsubs=-1</dt> 
<dd>Discard reads with fewer than this many substitutions.</dd> 
<dt>insfilter=-1</dt> 
<dd>Discard reads with more than this many insertions.</dd> 
<dt>delfilter=-1</dt> 
<dd>Discard reads with more than this many deletions.</dd> 
<dt>indelfilter=-1</dt> 
<dd>Discard reads with more than this many indels.</dd> 
<dt>editfilter=-1</dt> 
<dd>Discard reads with more than this many edits.</dd> 
<dt>inslenfilter=-1</dt> 
<dd>Discard reads with an insertion longer than this.</dd> 
<dt>dellenfilter=-1</dt> 
<dd>Discard reads with a deletion longer than this.</dd> 
<dt>minidfilter=-1.0</dt> 
<dd>Discard reads with identity below this (0-1).</dd> 
<dt>maxidfilter=1.0</dt> 
<dd>Discard reads with identity above this (0-1).</dd> 
<dt>clipfilter=-1</dt> 
<dd>Discard reads with more than this many soft-clipped bases.</dd>
</dl> <h3>Kmer counting and cardinality estimation:</h3>
<dl> 
<dt>k=0</dt> 
<dd>If positive, count the total number of kmers.</dd> 
<dt>cardinality=f</dt> 
<dd>(loglog) Count unique kmers using the LogLog algorithm.</dd> 
<dt>loglogbuckets=1999</dt> 
<dd>Use this many buckets for cardinality estimation.</dd>
</dl> <h3>Shortcuts</h3>
<p>The # symbol will be substituted for 1 and 2. The % symbol in out will be substituted for input name minus extensions. For example:</p>
<dl> 
 
<dd>reformat.sh in=read#.fq out=%.fa</dd>
</dl>
<p>...is equivalent to:</p>
<dl> 
 
<dd>reformat.sh in1=read1.fq in2=read2.fq out1=read1.fa out2=read2.fa</dd>
</dl> <h3>Java Parameters</h3>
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
<p>Written by Brian Bushnell (Last modified November 22, 2023)</p>
<p>Please contact Brian Bushnell at bbushnell@lbl.gov if you encounter any problems.</p>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
