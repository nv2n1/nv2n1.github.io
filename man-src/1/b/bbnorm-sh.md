---
title: "bbnorm.sh(1)"
name: "bbnorm-sh"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bbnorm-sh/"
description: "bbnorm.sh – Kmer-based error-correction and normalization tool"
---

<p>bbnorm.sh – Kmer-based error-correction and normalization tool</p> <h2>SYNOPSIS</h2>
<pre><code>bbnorm.sh in=&lt;input&gt; out=&lt;reads to keep&gt; outt=&lt;reads to toss&gt; hist=&lt;histogram output&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Normalizes read depth based on kmer counts. Can also error-correct, bin reads by kmer depth, and generate a kmer depth histogram. However, Tadpole has superior error-correction to BBNorm. Please read bbmap/docs/guides/BBNormGuide.txt for more information.</p> <h2>OPTIONS</h2> <h3>Input parameters</h3>
<dl> 
<dt>in=null</dt> 
<dd>Primary input. Use in2 for paired reads in a second file</dd> 
<dt>in2=null</dt> 
<dd>Second input file for paired reads in two files</dd> 
<dt>extra=null</dt> 
<dd>Additional files to use for input (generating hash table) but not for output</dd> 
<dt>fastareadlen=2^31</dt> 
<dd>Break up FASTA reads longer than this. Can be useful when processing scaffolded genomes</dd> 
<dt>tablereads=-1</dt> 
<dd>Use at most this many reads when building the hashtable (<b>-1</b> means all)</dd> 
<dt>kmersample=1</dt> 
<dd>Process every nth kmer, and skip the rest</dd> 
<dt>readsample=1</dt> 
<dd>Process every nth read, and skip the rest</dd> 
<dt>interleaved=auto</dt> 
<dd>May be set to true or false to force the input read file to override autodetection of the input file as paired interleaved.</dd> 
<dt>qin=auto</dt> 
<dd>ASCII offset for input quality. May be 33 (Sanger), 64 (Illumina), or auto.</dd>
</dl> <h3>Output parameters</h3>
<dl> 
<dt>out=&lt;file&gt;</dt> 
<dd>File for normalized or corrected reads. Use out2 for paired reads in a second file</dd> 
<dt>outt=&lt;file&gt;</dt> 
<dd>(outtoss) File for reads that were excluded from primary output</dd> 
<dt>reads=-1</dt> 
<dd>Only process this number of reads, then quit (<b>-1</b> means all)</dd> 
<dt>sampleoutput=t</dt> 
<dd>Use sampling on output as well as input (not used if sample rates are 1)</dd> 
<dt>keepall=f</dt> 
<dd>Set to true to keep all reads (e.g. if you just want error correction).</dd> 
<dt>zerobin=f</dt> 
<dd>Set to true if you want kmers with a count of 0 to go in the 0 bin instead of the 1 bin in histograms.</dd>
<dd>Default is false, to prevent confusion about how there can be 0-count kmers. The reason is that based on the 'minq' and 'minprob' settings, some kmers may be excluded from the bloom filter.</dd></dl>
<dl> 
<dt>tmpdir=</dt> 
<dd>This will specify a directory for temp files (only needed for multipass runs). If null, they will be written to the output directory.</dd> 
<dt>usetempdir=t</dt> 
<dd>Allows enabling/disabling of temporary directory; if disabled, temp files will be written to the output directory.</dd> 
<dt>qout=auto</dt> 
<dd>ASCII offset for output quality. May be 33 (Sanger), 64 (Illumina), or auto (same as input).</dd> 
<dt>rename=f</dt> 
<dd>Rename reads based on their kmer depth.</dd>
</dl> <h3>Hashing parameters</h3>
<dl> 
<dt>k=31</dt> 
<dd>Kmer length (values under 32 are most efficient, but arbitrarily high values are supported)</dd> 
<dt>bits=32</dt> 
<dd>Bits per cell in bloom filter; must be 2, 4, 8, 16, or 32. Maximum kmer depth recorded is 2^cbits. Automatically reduced to 16 in 2-pass.</dd>
<dd>Large values decrease accuracy for a fixed amount of memory, so use the lowest number you can that will still capture highest-depth kmers.</dd></dl>
<dl> 
<dt>hashes=3</dt> 
<dd>Number of times each kmer is hashed and stored. Higher is slower.</dd>
<dd>Higher is MORE accurate if there is enough memory, and LESS accurate if there is not enough memory.</dd></dl>
<dl> 
<dt>prefilter=f</dt> 
<dd>True is slower, but generally more accurate; filters out low-depth kmers from the main hashtable. The prefilter is more memory-efficient because it uses 2-bit cells.</dd> 
<dt>prehashes=2</dt> 
<dd>Number of hashes for prefilter.</dd> 
<dt>prefilterbits=2</dt> 
<dd>(pbits) Bits per cell in prefilter.</dd> 
<dt>prefiltersize=0.35</dt> 
<dd>Fraction of memory to allocate to prefilter.</dd> 
<dt>buildpasses=1</dt> 
<dd>More passes can sometimes increase accuracy by iteratively removing low-depth kmers</dd> 
<dt>minq=6</dt> 
<dd>Ignore kmers containing bases with quality below this</dd> 
<dt>minprob=0.5</dt> 
<dd>Ignore kmers with overall probability of correctness below this</dd> 
<dt>threads=auto</dt> 
<dd>(t) Spawn exactly X hashing threads (default is number of logical processors). Total active threads may exceed X due to I/O threads.</dd> 
<dt>rdk=t</dt> 
<dd>(removeduplicatekmers) When true, a kmer's count will only be incremented once per read pair, even if that kmer occurs more than once.</dd>
</dl> <h3>Normalization parameters</h3>
<dl> 
<dt>fixspikes=f</dt> 
<dd>(fs) Do a slower, high-precision bloom filter lookup of kmers that appear to have an abnormally high depth due to collisions.</dd> 
<dt>target=100</dt> 
<dd>(tgt) Target normalization depth. NOTE: All depth parameters control kmer depth, not read depth.</dd>
<dd>For kmer depth Dk, read depth Dr, read length R, and kmer size K: Dr=Dk*(R/(R-K+1))</dd></dl>
<dl> 
<dt>maxdepth=-1</dt> 
<dd>(max) Reads will not be downsampled when below this depth, even if they are above the target depth.</dd> 
<dt>mindepth=5</dt> 
<dd>(min) Kmers with depth below this number will not be included when calculating the depth of a read.</dd> 
<dt>minkmers=15</dt> 
<dd>(mgkpr) Reads must have at least this many kmers over min depth to be retained. Aka 'mingoodkmersperread'.</dd> 
<dt>percentile=54.0</dt> 
<dd>(dp) Read depth is by default inferred from the 54th percentile of kmer depth, but this may be changed to any number 1-100.</dd> 
<dt>uselowerdepth=t</dt> 
<dd>(uld) For pairs, use the depth of the lower read as the depth proxy.</dd> 
<dt>deterministic=t</dt> 
<dd>(dr) Generate random numbers deterministically to ensure identical output between multiple runs. May decrease speed with a huge number of threads.</dd> 
<dt>passes=2</dt> 
<dd>(p) 1 pass is the basic mode. 2 passes (default) allows greater accuracy, error detection, better contol of output depth.</dd>
</dl> <h3>Error detection parameters</h3>
<dl> 
<dt>hdp=90.0</dt> 
<dd>(highdepthpercentile) Position in sorted kmer depth array used as proxy of a read's high kmer depth.</dd> 
<dt>ldp=25.0</dt> 
<dd>(lowdepthpercentile) Position in sorted kmer depth array used as proxy of a read's low kmer depth.</dd> 
<dt>tossbadreads=f</dt> 
<dd>(tbr) Throw away reads detected as containing errors.</dd> 
<dt>requirebothbad=f</dt> 
<dd>(rbb) Only toss bad pairs if both reads are bad.</dd> 
<dt>errordetectratio=125</dt> 
<dd>(edr) Reads with a ratio of at least this much between their high and low depth kmers will be classified as error reads.</dd> 
<dt>highthresh=12</dt> 
<dd>(ht) Threshold for high kmer. A high kmer at this or above are considered non-error.</dd> 
<dt>lowthresh=3</dt> 
<dd>(lt) Threshold for low kmer. Kmers at this and below are always considered errors.</dd>
</dl> <h3>Error correction parameters</h3>
<dl> 
<dt>ecc=f</dt> 
<dd>Set to true to correct errors. NOTE: Tadpole is now preferred for ecc as it does a better job.</dd> 
<dt>ecclimit=3</dt> 
<dd>Correct up to this many errors per read. If more are detected, the read will remain unchanged.</dd> 
<dt>errorcorrectratio=140</dt> 
<dd>(ecr) Adjacent kmers with a depth ratio of at least this much between will be classified as an error.</dd> 
<dt>echighthresh=22</dt> 
<dd>(echt) Threshold for high kmer. A kmer at this or above may be considered non-error.</dd> 
<dt>eclowthresh=2</dt> 
<dd>(eclt) Threshold for low kmer. Kmers at this and below are considered errors.</dd> 
<dt>eccmaxqual=127</dt> 
<dd>Do not correct bases with quality above this value.</dd> 
<dt>aec=f</dt> 
<dd>(aggressiveErrorCorrection) Sets more aggressive values of ecr=100, ecclimit=7, echt=16, eclt=3.</dd> 
<dt>cec=f</dt> 
<dd>(conservativeErrorCorrection) Sets more conservative values of ecr=180, ecclimit=2, echt=30, eclt=1, sl=4, pl=4.</dd> 
<dt>meo=f</dt> 
<dd>(markErrorsOnly) Marks errors by reducing quality value of suspected errors; does not correct anything.</dd> 
<dt>mue=t</dt> 
<dd>(markUncorrectableErrors) Marks errors only on uncorrectable reads; requires 'ecc=t'.</dd> 
<dt>overlap=f</dt> 
<dd>(ecco) Error correct by read overlap.</dd>
</dl> <h3>Depth binning parameters</h3>
<dl> 
<dt>lowbindepth=10</dt> 
<dd>(lbd) Cutoff for low depth bin.</dd> 
<dt>highbindepth=80</dt> 
<dd>(hbd) Cutoff for high depth bin.</dd> 
<dt>outlow=&lt;file&gt;</dt> 
<dd>Pairs in which both reads have a median below lbd go into this file.</dd> 
<dt>outhigh=&lt;file&gt;</dt> 
<dd>Pairs in which both reads have a median above hbd go into this file.</dd> 
<dt>outmid=&lt;file&gt;</dt> 
<dd>All other pairs go into this file.</dd>
</dl> <h3>Histogram parameters</h3>
<dl> 
<dt>hist=&lt;file&gt;</dt> 
<dd>Specify a file to write the input kmer depth histogram.</dd> 
<dt>histout=&lt;file&gt;</dt> 
<dd>Specify a file to write the output kmer depth histogram.</dd> 
<dt>histcol=3</dt> 
<dd>(histogramcolumns) Number of histogram columns, 2 or 3.</dd> 
<dt>pzc=f</dt> 
<dd>(printzerocoverage) Print lines in the histogram with zero coverage.</dd> 
<dt>histlen=1048576</dt> 
<dd>Max kmer depth displayed in histogram. Also affects statistics displayed, but does not affect normalization.</dd>
</dl> <h3>Peak calling parameters</h3>
<dl> 
<dt>peaks=&lt;file&gt;</dt> 
<dd>Write the peaks to this file. Default is stdout.</dd> 
<dt>minHeight=2</dt> 
<dd>(h) Ignore peaks shorter than this.</dd> 
<dt>minVolume=5</dt> 
<dd>(v) Ignore peaks with less area than this.</dd> 
<dt>minWidth=3</dt> 
<dd>(w) Ignore peaks narrower than this.</dd> 
<dt>minPeak=2</dt> 
<dd>(minp) Ignore peaks with an X-value below this.</dd> 
<dt>maxPeak=BIG</dt> 
<dd>(maxp) Ignore peaks with an X-value above this.</dd> 
<dt>maxPeakCount=8</dt> 
<dd>(maxpc) Print up to this many peaks (prioritizing height).</dd>
</dl> <h3>Java Parameters:</h3>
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
<p>Written by Brian Bushnell (Last modified October 19, 2017)</p>
<p>Please contact Brian Bushnell at bbushnell@lbl.gov if you encounter any problems, or post at: http://seqanswers.com/forums/showthread.php?t=41057</p>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
