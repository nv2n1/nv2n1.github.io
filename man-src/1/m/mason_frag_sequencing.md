---
title: "mason_frag_sequencing(1)"
name: "mason_frag_sequencing"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mason_frag_sequencing/"
description: "mason_frag_sequencing – Fragment Sequencing Simulation"
---

<p>mason_frag_sequencing – Fragment Sequencing Simulation</p> <h2>SYNOPSIS</h2>
<pre><code>mason_frag_sequencing [OPTIONS] -i IN.fa -o OUT.{fa,fq} [-or OUT2.{fa,fq}]</code></pre><h2>DESCRIPTION</h2>
<p>Given a FASTA file with fragments, simulate sequencing thereof.</p>
<p>This program is a more lightweight version of mason_sequencing without support for the application of VCF and fragment sampling. Output of SAM is also not available. However, it uses the same code for the simulation of the reads as the more powerful mason_simulator.</p>
<p>You can use mason_frag_sequencing if you want to implement you rown fragmentation behaviour, e.g. if you have implemented your own bias models.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Low verbosity.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Higher verbosity.</dd> 
<dt><b>-vv</b>, <b>--very-verbose</b></dt> 
<dd>Highest verbosity.</dd> 
<dt><b>--seed</b> <i>UINT64</i></dt> 
<dd>Seed to use for random number generator. Default: <i>0</i>.</dd> 
<dt><b>-i</b>, <b>--in</b> <i>INPUT_FILE</i></dt> 
<dd>Path to input file. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>-o</b>, <b>--out</b> <i>OUTPUT_FILE</i></dt> 
<dd>Output of single-end/left end reads. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>-or</b>, <b>--out-right</b> <i>OUTPUT_FILE</i></dt> 
<dd>Output of right reads. Giving this options enables paired-end simulation. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>--force-single-end</b></dt> 
<dd>Force single-end simulation although --out-right is given.</dd>
</dl> <h3>Global Read Simulation Options:</h3>
<dl> 
<dt><b>--seq-technology</b> <i>STRING</i></dt> 
<dd>Set sequencing technology to simulate. One of <i>illumina</i>, <i>454</i>, and <i>sanger</i>. Default: <i>illumina</i>.</dd> 
<dt><b>--seq-mate-orientation</b> <i>STRING</i></dt> 
<dd>Orientation for paired reads. See section Read Orientation below. One of <i>FR</i>, <i>RF</i>, <i>FF</i>, and <i>FF2</i>. Default: <i>FR</i>.</dd> 
<dt><b>--seq-strands</b> <i>STRING</i></dt> 
<dd>Strands to simulate from, only applicable to paired sequencing simulation. One of <i>forward</i>, <i>reverse</i>, and <i>both</i>. Default: <i>both</i>.</dd> 
<dt><b>--embed-read-info</b></dt> 
<dd>Whether or not to embed read information.</dd> 
<dt><b>--read-name-prefix</b> <i>STRING</i></dt> 
<dd>Read names will have this prefix. Default: <i>simulated.</i>.</dd>
</dl> <h3>BS-Seq Options:</h3>
<dl> 
<dt><b>--enable-bs-seq</b></dt> 
<dd>Enable BS-seq simulation.</dd> 
<dt><b>--bs-seq-protocol</b> <i>STRING</i></dt> 
<dd>Protocol to use for BS-Seq simulation. One of <i>directional</i> and <i>undirectional</i>. Default: <i>directional</i>.</dd> 
<dt><b>--bs-seq-conversion-rate</b> <i>DOUBLE</i></dt> 
<dd>Conversion rate for unmethylated Cs to become Ts. In range [0..1]. Default: <i>0.99</i>.</dd>
</dl> <h3>Illumina Options:</h3>
<dl> 
<dt><b>--illumina-read-length</b> <i>INTEGER</i></dt> 
<dd>Read length for Illumina simulation. In range [1..inf]. Default: <i>100</i>.</dd> 
<dt><b>--illumina-error-profile-file</b> <i>INPUT_FILE</i></dt> 
<dd>Path to file with Illumina error profile. The file must be a text file with floating point numbers separated by space, each giving a positional error rate. Valid filetype is: <i>.txt</i>.</dd> 
<dt><b>--illumina-prob-insert</b> <i>DOUBLE</i></dt> 
<dd>Insert per-base probability for insertion in Illumina sequencing. In range [0..1]. Default: <i>0.00005</i>.</dd> 
<dt><b>--illumina-prob-deletion</b> <i>DOUBLE</i></dt> 
<dd>Insert per-base probability for deletion in Illumina sequencing. In range [0..1]. Default: <i>0.00005</i>.</dd> 
<dt><b>--illumina-prob-mismatch-scale</b> <i>DOUBLE</i></dt> 
<dd>Scaling factor for Illumina mismatch probability. In range [0..inf]. Default: <i>1.0</i>.</dd> 
<dt><b>--illumina-prob-mismatch</b> <i>DOUBLE</i></dt> 
<dd>Average per-base mismatch probability in Illumina sequencing. In range [0.0..1.0]. Default: <i>0.004</i>.</dd> 
<dt><b>--illumina-prob-mismatch-begin</b> <i>DOUBLE</i></dt> 
<dd>Per-base mismatch probability of first base in Illumina sequencing. In range [0.0..1.0]. Default: <i>0.002</i>.</dd> 
<dt><b>--illumina-prob-mismatch-end</b> <i>DOUBLE</i></dt> 
<dd>Per-base mismatch probability of last base in Illumina sequencing. In range [0.0..1.0]. Default: <i>0.012</i>.</dd> 
<dt><b>--illumina-position-raise</b> <i>DOUBLE</i></dt> 
<dd>Point where the error curve raises in relation to read length. In range [0.0..1.0]. Default: <i>0.66</i>.</dd> 
<dt><b>--illumina-quality-mean-begin</b> <i>DOUBLE</i></dt> 
<dd>Mean PHRED quality for non-mismatch bases of first base in Illumina sequencing. Default: <i>40.0</i>.</dd> 
<dt><b>--illumina-quality-mean-end</b> <i>DOUBLE</i></dt> 
<dd>Mean PHRED quality for non-mismatch bases of last base in Illumina sequencing. Default: <i>39.5</i>.</dd> 
<dt><b>--illumina-quality-stddev-begin</b> <i>DOUBLE</i></dt> 
<dd>Standard deviation of PHRED quality for non-mismatch bases of first base in Illumina sequencing. Default: <i>0.05</i>.</dd> 
<dt><b>--illumina-quality-stddev-end</b> <i>DOUBLE</i></dt> 
<dd>Standard deviation of PHRED quality for non-mismatch bases of last base in Illumina sequencing. Default: <i>10.0</i>.</dd> 
<dt><b>--illumina-mismatch-quality-mean-begin</b> <i>DOUBLE</i></dt> 
<dd>Mean PHRED quality for mismatch bases of first base in Illumina sequencing. Default: <i>40.0</i>.</dd> 
<dt><b>--illumina-mismatch-quality-mean-end</b> <i>DOUBLE</i></dt> 
<dd>Mean PHRED quality for mismatch bases of last base in Illumina sequencing. Default: <i>30.0</i>.</dd> 
<dt><b>--illumina-mismatch-quality-stddev-begin</b> <i>DOUBLE</i></dt> 
<dd>Standard deviation of PHRED quality for mismatch bases of first base in Illumina sequencing. Default: <i>3.0</i>.</dd> 
<dt><b>--illumina-mismatch-quality-stddev-end</b> <i>DOUBLE</i></dt> 
<dd>Standard deviation of PHRED quality for mismatch bases of last base in Illumina sequencing. Default: <i>15.0</i>.</dd> 
<dt><b>--illumina-left-template-fastq</b> <i>INPUT_FILE</i></dt> 
<dd>FASTQ file to use for a template for left-end reads. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>--illumina-right-template-fastq</b> <i>INPUT_FILE</i></dt> 
<dd>FASTQ file to use for a template for right-end reads. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd>
</dl> <h3>Sanger Sequencing Options:</h3>
<dl> 
<dt><b>--sanger-read-length-model</b> <i>STRING</i></dt> 
<dd>The model to use for sampling the Sanger read length. One of <i>normal</i> and <i>uniform</i>. Default: <i>normal</i>.</dd> 
<dt><b>--sanger-read-length-min</b> <i>INTEGER</i></dt> 
<dd>The minimal read length when the read length is sampled uniformly. In range [0..inf]. Default: <i>400</i>.</dd> 
<dt><b>--sanger-read-length-max</b> <i>INTEGER</i></dt> 
<dd>The maximal read length when the read length is sampled uniformly. In range [0..inf]. Default: <i>600</i>.</dd> 
<dt><b>--sanger-read-length-mean</b> <i>DOUBLE</i></dt> 
<dd>The mean read length when the read length is sampled with normal distribution. In range [0..inf]. Default: <i>400</i>.</dd> 
<dt><b>--sanger-read-length-error</b> <i>DOUBLE</i></dt> 
<dd>The read length standard deviation when the read length is sampled uniformly. In range [0..inf]. Default: <i>40</i>.</dd> 
<dt><b>--sanger-prob-mismatch-scale</b> <i>DOUBLE</i></dt> 
<dd>Scaling factor for Sanger mismatch probability. In range [0..inf]. Default: <i>1.0</i>.</dd> 
<dt><b>--sanger-prob-mismatch-begin</b> <i>DOUBLE</i></dt> 
<dd>Per-base mismatch probability of first base in Sanger sequencing. In range [0.0..1.0]. Default: <i>0.005</i>.</dd> 
<dt><b>--sanger-prob-mismatch-end</b> <i>DOUBLE</i></dt> 
<dd>Per-base mismatch probability of last base in Sanger sequencing. In range [0.0..1.0]. Default: <i>0.001</i>.</dd> 
<dt><b>--sanger-prob-insertion-begin</b> <i>DOUBLE</i></dt> 
<dd>Per-base insertion probability of first base in Sanger sequencing. In range [0.0..1.0]. Default: <i>0.0025</i>.</dd> 
<dt><b>--sanger-prob-insertion-end</b> <i>DOUBLE</i></dt> 
<dd>Per-base insertion probability of last base in Sanger sequencing. In range [0.0..1.0]. Default: <i>0.005</i>.</dd> 
<dt><b>--sanger-prob-deletion-begin</b> <i>DOUBLE</i></dt> 
<dd>Per-base deletion probability of first base in Sanger sequencing. In range [0.0..1.0]. Default: <i>0.0025</i>.</dd> 
<dt><b>--sanger-prob-deletion-end</b> <i>DOUBLE</i></dt> 
<dd>Per-base deletion probability of last base in Sanger sequencing. In range [0.0..1.0]. Default: <i>0.005</i>.</dd> 
<dt><b>--sanger-quality-match-start-mean</b> <i>DOUBLE</i></dt> 
<dd>Mean PHRED quality for non-mismatch bases of first base in Sanger sequencing. Default: <i>40.0</i>.</dd> 
<dt><b>--sanger-quality-match-end-mean</b> <i>DOUBLE</i></dt> 
<dd>Mean PHRED quality for non-mismatch bases of last base in Sanger sequencing. Default: <i>39.5</i>.</dd> 
<dt><b>--sanger-quality-match-start-stddev</b> <i>DOUBLE</i></dt> 
<dd>Mean PHRED quality for non-mismatch bases of first base in Sanger sequencing. Default: <i>0.1</i>.</dd> 
<dt><b>--sanger-quality-match-end-stddev</b> <i>DOUBLE</i></dt> 
<dd>Mean PHRED quality for non-mismatch bases of last base in Sanger sequencing. Default: <i>2</i>.</dd> 
<dt><b>--sanger-quality-error-start-mean</b> <i>DOUBLE</i></dt> 
<dd>Mean PHRED quality for erroneous bases of first base in Sanger sequencing. Default: <i>30</i>.</dd> 
<dt><b>--sanger-quality-error-end-mean</b> <i>DOUBLE</i></dt> 
<dd>Mean PHRED quality for erroneous bases of last base in Sanger sequencing. Default: <i>20</i>.</dd> 
<dt><b>--sanger-quality-error-start-stddev</b> <i>DOUBLE</i></dt> 
<dd>Mean PHRED quality for erroneous bases of first base in Sanger sequencing. Default: <i>2</i>.</dd> 
<dt><b>--sanger-quality-error-end-stddev</b> <i>DOUBLE</i></dt> 
<dd>Mean PHRED quality for erroneous bases of last base in Sanger sequencing. Default: <i>5</i>.</dd>
</dl> <h3>454 Sequencing Options:</h3>
<dl> 
<dt><b>--454-read-length-model</b> <i>STRING</i></dt> 
<dd>The model to use for sampling the 454 read length. One of <i>normal</i> and <i>uniform</i>. Default: <i>normal</i>.</dd> 
<dt><b>--454-read-length-min</b> <i>INTEGER</i></dt> 
<dd>The minimal read length when the read length is sampled uniformly. In range [0..inf]. Default: <i>10</i>.</dd> 
<dt><b>--454-read-length-max</b> <i>INTEGER</i></dt> 
<dd>The maximal read length when the read length is sampled uniformly. In range [0..inf]. Default: <i>600</i>.</dd> 
<dt><b>--454-read-length-mean</b> <i>DOUBLE</i></dt> 
<dd>The mean read length when the read length is sampled with normal distribution. In range [0..inf]. Default: <i>400</i>.</dd> 
<dt><b>--454-read-length-stddev</b> <i>DOUBLE</i></dt> 
<dd>The read length standard deviation when the read length is sampled with normal distribution. In range [0..inf]. Default: <i>40</i>.</dd> 
<dt><b>--454-no-sqrt-in-std-dev</b></dt> 
<dd>For error model, if set then (sigma = k * r)) is used, otherwise (sigma = k * sqrt(r)).</dd> 
<dt><b>--454-proportionality-factor</b> <i>DOUBLE</i></dt> 
<dd>Proportionality factor for calculating the standard deviation proportional to the read length. In range [0..inf]. Default: <i>0.15</i>.</dd> 
<dt><b>--454-background-noise-mean</b> <i>DOUBLE</i></dt> 
<dd>Mean of lognormal distribution to use for the noise. In range [0..inf]. Default: <i>0.23</i>.</dd> 
<dt><b>--454-background-noise-stddev</b> <i>DOUBLE</i></dt> 
<dd>Standard deviation of lognormal distribution to use for the noise. In range [0..inf]. Default: <i>0.15</i>.</dd>
</dl> <h2>SEQUENCING SIMULATION</h2>
<p>Simulation of base qualities is disabled when writing out FASTA files. Simulation of paired-end sequencing is enabled when specifying two output files.</p> <h2>READ ORIENTATION</h2>
<p>You can use the <b>--mate-orientation</b> to set the relative orientation when doing paired-end sequencing. The valid values are given in the following.</p>
<dl> 
<dt>FR</dt> 
<dd>Reads are inward-facing, the same as Illumina paired-end reads: R1 --&gt; &lt;-- R2.</dd> 
<dt>RF</dt> 
<dd>Reads are outward-facing, the same as Illumina mate-pair reads: R1 &lt;-- --&gt; R2.</dd> 
<dt>FF</dt> 
<dd>Reads are on the same strand: R1 --&gt; --&gt; R2.</dd> 
<dt>FF2</dt> 
<dd>Reads are on the same strand but the &quot;right&quot; reads are sequenced to the left of the &quot;left&quot; reads, same as 454 paired: R2 --&gt; --&gt; R1.</dd>
</dl> <h2>PARALLELISM</h2>
<dl> 
<dt><b>General</b></dt> 
<dd>The contigs are processed sequentially. For each contig, the fragments/reads are simulated in parallel by `--num-threads` many threads. The threads simulate batches of `chunks-size` many fragments each. This is done until no more fragments are left to be simulated.</dd> 
<dt><b>CPU-Utilization</b></dt> 
<dd>When the number of fragments to simulate per contig is low, it may happen that not all threads are utilized. For example, when there are 20,000 fragments to simulate for a contig, 32 threads are available, and each thread simulates batches of 1000 (`--chunk-size`) fragments, only 20 threads are utilized. Hence, `--chunk-size` affects CPU-utilization. However, very low chunk-sizes also lead to a large overhead, especially when using only one thread. While we set a sensible default, perfomance gains may be achieved by trying different chunk-sizes.</dd> 
<dt><b>Randomization</b></dt> 
<dd>Both `--chunk-size` and `--num-threads` affect randomization. Different values for these parameters yield different results.</dd>
</dl>
