---
title: "dedupe.sh(1)"
name: "dedupe-sh"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dedupe-sh/"
description: "dedupe.sh – Simplifies assemblies by removing duplicate or contained"
---

<p>dedupe.sh – Simplifies assemblies by removing duplicate or contained</p> <h2>SYNOPSIS</h2>
<pre><code>dedupe.sh in=&lt;file or stdin&gt; out=&lt;file or stdout&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Accepts one or more files containing sets of sequences (reads or scaffolds). Removes duplicate sequences, which may be specified to be exact matches, subsequences, or sequences within some percent identity. Can also find overlapping sequences and group them into clusters. Please read bbmap/docs/guides/DedupeGuide.txt for more information.</p> <h2>EXAMPLES</h2>
<p>An example of running Dedupe for clustering short reads:</p>
<dl> 
 
<dd>dedupe.sh in=x.fq am=f ac=f fo c pc rnc=f mcs=4 mo=100 s=1 pto cc qin=33 csf=stats.txt pattern=cluster_%.fq dot=graph.dot</dd>
</dl>
<p>Input may be fasta or fastq, compressed or uncompressed. Output may be stdout or a file. With no output parameter, data will be written to stdout. If 'out=null', there will be no output, but statistics will still be printed. You can also use 'dedupe &lt;infile&gt; &lt;outfile&gt;' without the 'in=' and 'out='.</p> <h2>OPTIONS</h2> <h3>I/O parameters</h3>
<dl> 
<dt>in=&lt;file,file&gt;</dt> 
<dd>A single file or a comma-delimited list of files.</dd> 
<dt>out=&lt;file&gt;</dt> 
<dd>Destination for all output contigs.</dd> 
<dt>pattern=&lt;file&gt;</dt> 
<dd>Clusters will be written to individual files, where the '%' symbol in the pattern is replaced by cluster number.</dd> 
<dt>outd=&lt;file&gt;</dt> 
<dd>Optional; removed duplicates will go here.</dd> 
<dt>csf=&lt;file&gt;</dt> 
<dd>(clusterstatsfile) Write a list of cluster names and sizes.</dd> 
<dt>dot=&lt;file&gt;</dt> 
<dd>(graph) Write a graph in dot format. Requires 'fo' and 'pc' flags.</dd> 
<dt>threads=auto</dt> 
<dd>(t) Set number of threads to use; default is number of logical processors.</dd> 
<dt>overwrite=t</dt> 
<dd>(ow) Set to false to force the program to abort rather than overwrite an existing file.</dd> 
<dt>showspeed=t</dt> 
<dd>(ss) Set to 'f' to suppress display of processing speed.</dd> 
<dt>minscaf=0</dt> 
<dd>(ms) Ignore contigs/scaffolds shorter than this.</dd> 
<dt>interleaved=auto</dt> 
<dd>If true, forces fastq input to be paired and interleaved.</dd> 
<dt>ziplevel=2</dt> 
<dd>Set to 1 (lowest) through 9 (max) to change compression level; lower compression is faster.</dd>
</dl> <h3>Output format parameters</h3>
<dl> 
<dt>storename=t</dt> 
<dd>(sn) Store scaffold names (set false to save memory).</dd> 
<dt>#addpairnum=f</dt> 
<dd>Add .1 and .2 to numeric id of read1 and read2.</dd> 
<dt>storequality=t</dt> 
<dd>(sq) Store quality values for fastq assemblies (set false to save memory).</dd> 
<dt>uniquenames=t</dt> 
<dd>(un) Ensure all output scaffolds have unique names. Uses more memory.</dd> 
<dt>numbergraphnodes=t</dt> 
<dd>(ngn) Label dot graph nodes with read numbers rather than read names.</dd> 
<dt>sort=f</dt> 
<dd>Sort output (otherwise it will be random). Options:</dd>
<dd>length: Sort by length</dd> 
 
<dd>quality: Sort by quality</dd> 
 
<dd>name: Sort by name</dd> 
 
<dd>id: Sort by input order</dd></dl>
<dl> 
<dt>ascending=f</dt> 
<dd>Sort in ascending order.</dd> 
<dt>ordered=f</dt> 
<dd>Output sequences in input order. Equivalent to sort=id ascending.</dd> 
<dt>renameclusters=f</dt> 
<dd>(rnc) Rename contigs to indicate which cluster they are in.</dd> 
<dt>printlengthinedges=f</dt> 
<dd>(ple) Print the length of contigs in edges.</dd>
</dl> <h3>Processing parameters</h3>
<dl> 
<dt>absorbrc=t</dt> 
<dd>(arc) Absorb reverse-complements as well as normal orientation.</dd> 
<dt>absorbmatch=t</dt> 
<dd>(am) Absorb exact matches of contigs.</dd> 
<dt>absorbcontainment=t</dt> 
<dd>(ac) Absorb full containments of contigs.</dd> 
<dt>#absorboverlap=f</dt> 
<dd>(ao) Absorb (merge) non-contained overlaps of contigs (TODO).</dd> 
<dt>findoverlap=f</dt> 
<dd>(fo) Find overlaps between contigs (containments and non-containments). Necessary for clustering.</dd> 
<dt>uniqueonly=f</dt> 
<dd>(uo) If true, all copies of duplicate reads will be discarded, rather than keeping 1.</dd> 
<dt>rmn=f</dt> 
<dd>(requirematchingnames) If true, both names and sequence must match.</dd> 
<dt>usejni=f</dt> 
<dd>(jni) Do alignments in C code, which is faster, if an edit distance is allowed. This will require compiling the C code; details are in <i>/jni/README.txt</i>.</dd>
</dl> <h3>Subset parameters</h3>
<dl> 
<dt>subsetcount=1</dt> 
<dd>(sstc) Number of subsets used to process the data; higher uses less memory.</dd> 
<dt>subset=0</dt> 
<dd>(sst) Only process reads whose ((ID%subsetcount)==subset).</dd>
</dl> <h3>Clustering parameters</h3>
<dl> 
<dt>cluster=f</dt> 
<dd>(c) Group overlapping contigs into clusters.</dd> 
<dt>pto=f</dt> 
<dd>(preventtransitiveoverlaps) Do not look for new edges between nodes in the same cluster.</dd> 
<dt>minclustersize=1</dt> 
<dd>(mcs) Do not output clusters smaller than this.</dd> 
<dt>pbr=f</dt> 
<dd>(pickbestrepresentative) Only output the single highest-quality read per cluster.</dd>
</dl> <h3>Cluster postprocessing parameters</h3>
<dl> 
<dt>processclusters=f</dt> 
<dd>(pc) Run the cluster processing phase, which performs the selected operations in this category. For example, pc AND cc must be enabled to perform cc.</dd> 
<dt>fixmultijoins=t</dt> 
<dd>(fmj) Remove redundant overlaps between the same two contigs.</dd> 
<dt>removecycles=t</dt> 
<dd>(rc) Remove all cycles so clusters form trees.</dd> 
<dt>cc=t</dt> 
<dd>(canonicizeclusters) Flip contigs so clusters have a single orientation.</dd> 
<dt>fcc=f</dt> 
<dd>(fixcanoncontradictions) Truncate graph at nodes with canonization disputes.</dd> 
<dt>foc=f</dt> 
<dd>(fixoffsetcontradictions) Truncate graph at nodes with offset disputes.</dd> 
<dt>mst=f</dt> 
<dd>(maxspanningtree) Remove cyclic edges, leaving only the longest edges that form a tree.</dd>
</dl> <h3>Overlap Detection Parameters</h3>
<dl> 
<dt>exact=t</dt> 
<dd>(ex) Only allow exact symbol matches. When false, an 'N' will match any symbol.</dd> 
<dt>touppercase=t</dt> 
<dd>(tuc) Convert input bases to upper-case; otherwise, lower-case will not match.</dd> 
<dt>maxsubs=0</dt> 
<dd>(s) Allow up to this many mismatches (substitutions only, no indels). May be set higher than maxedits.</dd> 
<dt>maxedits=0</dt> 
<dd>(e) Allow up to this many edits (subs or indels). Higher is slower.</dd> 
<dt>minidentity=100</dt> 
<dd>(mid) Absorb contained sequences with percent identity of at least this (includes indels).</dd> 
<dt>minlengthpercent=0</dt> 
<dd>(mlp) Smaller contig must be at least this percent of larger contig's length to be absorbed.</dd> 
<dt>minoverlappercent=0</dt> 
<dd>(mop) Overlap must be at least this percent of smaller contig's length to cluster and merge.</dd> 
<dt>minoverlap=200</dt> 
<dd>(mo) Overlap must be at least this long to cluster and merge.</dd> 
<dt>depthratio=0</dt> 
<dd>(dr) When non-zero, overlaps will only be formed between reads with a depth ratio of at most this. Should be above 1. Depth is determined by parsing the read names; this information can be added by running KmerNormalize (khist.sh, bbnorm.sh, or ecc.sh) with the flag 'rename'</dd> 
<dt>k=31</dt> 
<dd>Seed length used for finding containments and overlaps. Anything shorter than k will not be found.</dd> 
<dt>numaffixmaps=1</dt> 
<dd>(nam) Number of prefixes/suffixes to index per contig. Higher is more sensitive, if edits are allowed.</dd> 
<dt>hashns=f</dt> 
<dd>Set to true to search for matches using kmers containing Ns. Can lead to extreme slowdown in some cases.</dd> 
<dt>#ignoreaffix1=f</dt> 
<dd>(ia1) Ignore first affix (for testing).</dd> 
<dt>#storesuffix=f</dt> 
<dd>(ss) Store suffix as well as prefix. Automatically set to true when doing inexact matches.</dd>
</dl> <h3>Other Parameters</h3>
<dl> 
<dt>qtrim=f</dt> 
<dd>Set to qtrim=rl to trim leading and trailing Ns.</dd> 
<dt>trimq=6</dt> 
<dd>Quality trim level.</dd> 
<dt>forcetrimleft=-1</dt> 
<dd>(ftl) If positive, trim bases to the left of this position (exclusive, 0-based).</dd> 
<dt>forcetrimright=-1</dt> 
<dd>(ftr) If positive, trim bases to the right of this position (exclusive, 0-based).</dd>
</dl> <h3>Note on Proteins / Amino Acids</h3>
<p>Dedupe supports amino acid space via the 'amino' flag. This also changes the default kmer length to 10. In amino acid mode, all flags related to canonicity and reverse-complementation are disabled, and nam (numaffixmaps) is currently limited to 2 per tip.</p> <h3>Java Parameters</h3>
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
<p>Written by Brian Bushnell and Jonathan Rood (Last modified November 20, 2017)</p>
<p>Please contact Brian Bushnell at bbushnell@lbl.gov if you encounter any problems.</p>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
