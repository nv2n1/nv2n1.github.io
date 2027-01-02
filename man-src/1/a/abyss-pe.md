---
title: "abyss-pe(1)"
name: "abyss-pe"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abyss-pe/"
description: "abyss-pe – assemble reads into contigs"
---

<p>abyss-pe – assemble reads into contigs</p> <h2>SYNOPSIS</h2>
<pre><code>abyss-pe [OPTION]... [PARAMETER=VALUE]... [MAKE_TARGET]...</code></pre><h2>DESCRIPTION</h2>
<p>Assemble the reads of the input files into contigs. The reads may be in FASTA, FASTQ, qseq, export, SRA, SAM or BAM format and may be compressed with gz, bz2 or xz and may be tarred.</p>
<p>abyss-pe is a Makefile script. Any options of make may also be used with abyss-pe.</p>
 <h3>Parameters of abyss-pe</h3>
<dl> 
<dt><b>name</b>, <b>JOB_NAME</b></dt> 
<dd>The name of this assembly. The resulting scaffolds will be stored in ${name}-scaffolds.fa.</dd> 
<dt><b>in</b></dt> 
<dd>input files. Use this variable when assembling data from a single library.</dd> 
<dt><b>lib</b></dt> 
<dd>a quoted list of whitespace-separated paired-end library names. Use this variable when assembling data from multiple paired-end libraries. For each library name in lib, the user must define a variable on the command line with the same name, which indicates the read files for that library. See <b>EXAMPLES</b> below for a concrete example of usage.</dd> 
<dt><b>pe</b></dt> 
<dd>list of paired-end libraries that will be used only for merging unitigs into contigs and will not contribute toward the consensus sequence.</dd> 
<dt><b>mp</b></dt> 
<dd>list of mate-pair libraries that will be used for scaffolding. Mate-pair libraries do not contribute toward the consensus sequence.</dd> 
<dt><b>long</b></dt> 
<dd>list of long sequence libraries that will be used for rescaffolding. long sequence libraries do not contribute toward the consensus sequence.</dd> 
<dt><b>se</b></dt> 
<dd>files containing single-end reads</dd> 
<dt><b>a</b></dt> 
<dd>maximum number of branches of a bubble [2]</dd> 
<dt><b>b</b></dt> 
<dd>maximum length of a bubble (bp) [&quot;&quot;] <br/> abyss-pe has two bubble popping stages. The default limits are 3*k bp for ABYSS and 10000 bp for PopBubbles.</dd> 
<dt><b>c</b></dt> 
<dd>minimum mean k-mer coverage of a unitig [sqrt(median)]</dd> 
<dt><b>d</b></dt> 
<dd>allowable error of a distance estimate (bp) [6]</dd> 
<dt><b>e</b></dt> 
<dd>minimum erosion k-mer coverage [round(sqrt(median))]</dd> 
<dt><b>E</b></dt> 
<dd>minimum erosion k-mer coverage per strand [1 if sqrt(median) &gt; 2 else 0]</dd> 
<dt><b>j</b></dt> 
<dd>number of threads [2]</dd> 
<dt><b>k</b></dt> 
<dd>size of a k-mer (when K is not set) or the span of a k-mer pair (when K is set)</dd> 
<dt><b>K</b></dt> 
<dd>size of a single k-mer in a k-mer pair (bp)</dd> 
<dt><b>l</b></dt> 
<dd>minimum alignment length of a read (bp) [40]</dd> 
<dt><b>m</b></dt> 
<dd>minimum overlap of two unitigs (bp) [k-1]</dd> 
<dt><b>n</b></dt> 
<dd>minimum number of pairs required for building contigs [10]</dd> 
<dt><b>N</b></dt> 
<dd>minimum number of pairs required for building scaffolds [n]</dd> 
<dt><b>p</b></dt> 
<dd>minimum sequence identity of a bubble [0.9]</dd> 
<dt><b>q</b></dt> 
<dd>minimum base quality when trimming [3] <br/> Trim bases from the ends of reads whose quality is less q.</dd> 
<dt><b>Q</b></dt> 
<dd>minimum base quality [0] <br/> Mask all bases of reads whose quality is less than Q as `N'.</dd> 
<dt><b>s</b></dt> 
<dd>minimum unitig size required for building contigs (bp) [1000] <br/> The seed length should be at least twice the value of k. If more sequence is assembled than the expected genome size, try increasing s.</dd> 
<dt><b>S</b></dt> 
<dd>minimum contig size required for building scaffolds (bp) [1000-10000]</dd> 
<dt><b>SS</b></dt> 
<dd>SS=--SS to assemble in strand-specific mode <br/> Requires that all libraries are strand-specific RNA-Seq libraries. Assumes that the first read in a read pair is reversed WRT the transcripts sequenced.</dd> 
<dt><b>t</b></dt> 
<dd>maximum length of blunt contigs to trim [k]</dd> 
<dt><b>v</b></dt> 
<dd>v=-v to enable verbose logging</dd> 
<dt><b>np</b>, <b>NSLOTS</b></dt> 
<dd>the number of processes of an MPI assembly</dd> 
<dt><b>mpirun</b></dt> 
<dd>the path to mpirun</dd> 
<dt><b>aligner</b></dt> 
<dd>The program to use to align the reads to the contigs [map]. <br/> Permitted values are: map, kaligner, bwa, bwasw, bowtie, bowtie2, dida. See the <b>DIDA</b> section below for further info on the dida option.</dd> 
<dt><b>cs</b></dt> 
<dd>convert colour-space contigs to nucleotide contigs following assembly</dd>
</dl> <h3>Options of make</h3>
<dl> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>Print the commands that would be executed, but do not execute them.</dd>
</dl> <h3>Make targets for abyss-pe</h3>
<dl> 
<dt><b>default</b></dt> 
<dd>Equivalent to `scaffolds scaffolds-dot stats'.</dd> 
<dt><b>unitigs</b></dt> 
<dd>Assemble unitigs.</dd> 
<dt><b>unitigs-dot</b></dt> 
<dd>Output the unitig overlap graph.</dd> 
<dt><b>pe-sam</b></dt> 
<dd>Map paired-end reads to the unitigs and output a SAM file. SAM file will only contain reads mapping to different contigs, and the read ID, sequence and quality strings will be replaced with '*' characters.</dd> 
<dt><b>pe-bam</b></dt> 
<dd>Map paired-end reads to the unitigs and output a BAM file. BAM file will only contain reads mapping to different contigs, and the read ID, sequence and quality strings will be replaced with '*' characters.</dd> 
<dt><b>pe-index</b></dt> 
<dd>Generate an index of the unitigs used by abyss-map.</dd> 
<dt><b>contigs</b></dt> 
<dd>Assemble contigs.</dd> 
<dt><b>contigs-dot</b></dt> 
<dd>Output the contig overlap graph.</dd> 
<dt><b>mp-sam</b></dt> 
<dd>Map mate-pair reads to the contigs and output a SAM file. SAM file will only contain reads mapping to different contigs, and the read ID, sequence and quality strings will be replaced with '*' characters.</dd> 
<dt><b>mp-bam</b></dt> 
<dd>Map mate-pair reads to the contigs and output a BAM file. BAM file will only contain reads mapping to different contigs, and the read ID, sequence and quality strings will be replaced with '*' characters.</dd> 
<dt><b>mp-index</b></dt> 
<dd>Generate an index of the contigs used by abyss-map.</dd> 
<dt><b>scaffolds</b></dt> 
<dd>Assemble scaffolds.</dd> 
<dt><b>scaffolds-dot</b></dt> 
<dd>Output the scaffold overlap graph.</dd> 
<dt><b>scaftigs</b></dt> 
<dd>Break scaffolds and generate AGP file.</dd> 
<dt><b>long-scaffs</b></dt> 
<dd>Rescaffold using RNA-Seq assembled contigs.</dd> 
<dt><b>long-scaffs-dot</b></dt> 
<dd>Output the RNA scaffold overlap graph.</dd> 
<dt><b>stats</b></dt> 
<dd>Display assembly contiguity statistics.</dd> 
<dt><b>clean</b></dt> 
<dd>Remove intermediate files.</dd> 
<dt><b>version</b></dt> 
<dd>Display the version of abyss-pe.</dd> 
<dt><b>versions</b></dt> 
<dd>Display the versions of all programs used by abyss-pe.</dd> 
<dt><b>help</b></dt> 
<dd>Display a helpful message.  </dd>
</dl> <h2>DIDA</h2>
<p>ABySS supports the use of DIDA (Distributed Indexing Dispatched Alignment), an MPI-based alignment framework for computing sequence alignments across multiple machines. To use DIDA with ABySS, first download and install DIDA from http://www.bcgsc.ca/platform/bioinfo/software/dida, then specify `dida` as the value of the <b>aligner</b> parameter to <b>abyss-pe</b>.</p>
 <h3>DIDA-related abyss-pe parameters</h3>
<dl> 
<dt><b>DIDA_MPIRUN</b></dt> 
<dd>The `mpirun` command used to run DIDA jobs.</dd> 
<dt><b>DIDA_RUN_OPTIONS</b></dt> 
<dd>Runtime options such as number of threads per MPI rank and values for environment variables (e.g. PATH, LD_LIBRARY_PATH). Run `abyss-dida --help` for a list of available options.</dd> 
<dt><b>DIDA_OPTIONS</b></dt> 
<dd>Options that are passed directly to the DIDA binary. For example, this can be used to control the minimum alignment length threshold. Run `dida-wrapper --help` for a list of available options.  </dd>
</dl> <h3>MPI COMPATIBILITY</h3>
<p>Due to its use of multi-threading, DIDA has known deadlocking issues with OpenMPI. Using the MPICH MPI library is strongly recommended when running assemblies with DIDA. Testing was done with MPICH 3.1.3, compiled with --enable-threads=funneled.</p>
 <h3>EXAMPLE</h3>
<p>The recommended runtime configuration for DIDA is 1 MPI rank per machine and 1 thread per CPU core. For example, to run an assembly across 3 cluster nodes with 12 cores each, do:</p>
<p>	abyss-pe k=64 name=ecoli in='reads1.fa reads2.fa' aligner=dida DIDA_RUN_OPTIONS='-j12' DIDA_MPIRUN='mpirun -np 3 -ppn 1 -bind-to board'</p>
<p>This example uses the MPICH command line options for `mpirun`. Here, `-np 3` indicates the number of MPI ranks, `-ppn 1` indicates the number of MPI ranks per &quot;node&quot;, and `-bind-to board` defines a &quot;node&quot; to be a motherboard (i.e. a full machine).</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>Any parameter that may be specified on the command line may also be specified in an environment variable.</p>
<dl> 
<dt><b>PATH</b></dt> 
<dd>must contain the directory where the ABySS executables are installed. Use `abyss-pe versions` to check that PATH is configured correctly.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>specifies a directory to use for temporary files</dd>
</dl> <h3>Scheduler integration</h3>
<p>ABySS integrates well with cluster job schedulers, such as: <br/> * SGE (Sun Grid Engine) <br/> * Portable Batch System (PBS) <br/> * Load Sharing Facility (LSF) <br/> * IBM LoadLeveler</p>
<p>The SGE environment variables JOB_NAME, SGE_TASK_ID and NSLOTS may be used to specify the parameters name, k and np, respectively, and similarly for other schedulers.</p> <h2>EXAMPLES</h2> <h3>One paired-end library</h3><p> abyss-pe k=64 name=ecoli in='reads1.fa reads2.fa'</p> <h3>Multiple paired-end libraries</h3><p> abyss-pe k=64 name=ecoli lib='lib1 lib2' \ <br/> lib1='lib1_1.fa lib1_2.fa' lib2='lib2_1.fa lib2_2.fa' \ <br/> se='se1.fa se2.fa'</p> <h3>Paired-end and mate-pair libraries</h3><p> abyss-pe k=64 name=ecoli lib='pe1 pe2' mp='mp1 mp2' \ <br/> pe1='pe1_1.fa pe1_2.fa' pe2='pe2_1.fa pe2_2.fa' \ <br/> mp1='mp1_1.fa mp1_2.fa' mp2='mp2_1.fa mp2_2.fa' \ <br/> se='se1.fa se2.fa'</p> <h3>Including RNA-Seq assemblies</h3><p> abyss-pe k=64 name=ecoli lib=pe1 mp=mp1 long=long1 \ <br/> pe1='pe1_1.fa pe1_2.fa' mp1='mp1_1.fa mp1_2.fa' \ <br/> long1=long1.fa</p> <h3>MPI</h3><p> abyss-pe np=8 k=64 name=ecoli in='reads1.fa reads2.fa'</p> <h3>SGE</h3><p> qsub -N ecoli -t 64 -pe openmpi 8 \ <br/> abyss-pe n=10 in='reads1.fa reads2.fa'</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-make/">make</a>(1), ABYSS(1)</p> <h2>AUTHOR</h2>
<p>Written by Shaun Jackman.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;abyss-users@googlegroups.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015 Canada's Michael Smith Genome Sciences Centre</p>
