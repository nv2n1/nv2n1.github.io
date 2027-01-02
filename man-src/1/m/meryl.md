---
title: "meryl(1)"
name: "meryl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-meryl/"
description: "meryl – in- and out-of-core kmer counting and utilities"
---

<p>meryl – in- and out-of-core kmer counting and utilities</p> <h2>SYNOPSIS</h2>
<h3>Estimating memory requirements</h3><p>meryl -P -m kmersize [-c #] [-p] -s seq.fasta</p><p>meryl -P -m kmersize [-c #] [-p] -n mercount</p><h3>Building a table</h3><p>meryl -B -m kmersize [-c #] [-p] [-v] [-f|-r|-C] [-L minoccurrence] [-U maxoccurrence] [-threads n | {-segments segments | -memory megabytes} [-configbatch [-sge jobname]]] -s seq.fasta -o tblprefix</p><p>meryl -countbatch number [-sgebuild "qsuboptionstring"] -o tblprefix</p><p>meryl -mergebatch number [-sgemerge "qsuboptionstring"] -o tblprefix</p><h3>Performing operations on a table</h3><p>meryl -M operation [-v] -s tblprefix [-s tblprefix2 ...] -o output</p><h3>Dumping a table</h3><p>meryl -Dh -s tblprefix</p><p>meryl -Dt -n mincount -s tblprefix</p><h2>DESCRIPTION</h2>
<p><b>meryl</b> computes the kmer content of genomic sequences. Kmer content is represented as a list of kmers and the number of times each occurs in the input sequences. The kmer can be restricted to only the forward kmer, only the reverse kmer, or the canonical kmer (lexicographically smaller of the forward and reverse kmer at each location). <b>Meryl</b> can report the histogram of counts, the list of kmers and their counts, or can perform mathematical and set operations on the processed data files.</p>
<p>The output of <b>meryl</b> is two binary files, called a meryl database, which can be quickly dumped to provide a histogram of counts, or the actual counts. A C++ library is supplied for direct access to the files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-P</b></dt> 
<dd>Estimate memory requirements. Given a sequence file (<b>-s</b>) or an upper limit on the number of mers in the file (<b>-n</b>), compute the table size (<b>-t</b> in build) to minimize the memory usage. This mode recognizes the following options:</dd>
</dl> <dl> 
<dt><b>-m</b><i> #</i></dt> 
<dd>size of a mer (required)</dd> 
<dt><b>-c</b><i> #</i></dt> 
<dd>homopolymer compression (optional)</dd> 
<dt><b>-p</b></dt> 
<dd>enable positions</dd> 
<dt><b>-s</b><i> seq.fasta</i></dt> 
<dd>Sequence file to be scanned to determine the number of mers</dd> 
<dt><b>-n</b><i> #</i></dt> 
<dd>compute params assuming file with this many mers in it</dd>
</dl>
<p>Only one of <b>-s</b>, <b>-n</b> need to be specified. If both are given, <b>-s</b> takes priority.</p> <dl> 
<dt><b>-B</b></dt> 
<dd>Compute the mer-count tables given a sequence file (<b>-s</b>) and lots of parameters. By default, both strands are processed.</dd>
</dl> <dl> 
<dt><b>-f</b></dt> 
<dd>only build for the forward strand</dd> 
<dt><b>-r</b></dt> 
<dd>only build for the reverse strand</dd> 
<dt><b>-C</b></dt> 
<dd>use canonical mers (assumes both strands)</dd> 
<dt><b>-L</b><i> #</i></dt> 
<dd>DON'T save mers that occur less than # times</dd> 
<dt><b>-U</b><i> #</i></dt> 
<dd>DON'T save mers that occur more than # times</dd> 
<dt><b>-m</b><i> #</i></dt> 
<dd>size of a mer (required)</dd> 
<dt><b>-c</b><i> #</i></dt> 
<dd>homopolymer compression (optional)</dd> 
<dt><b>-p</b></dt> 
<dd>enable positions</dd> 
<dt><b>-s</b><i> seq.fasta</i></dt> 
<dd>sequence to build the table for</dd> 
<dt><b>-o</b><i> tblprefix</i></dt> 
<dd>output table prefix</dd> 
<dt><b>-v</b></dt> 
<dd>entertain the user</dd>
</dl>
<p>The <b>meryl</b> process can run in one large memory batch, in many small memory batches, or under SGE control, all with or without using multiple CPU cores. By default, the computation is done as one large sequential process. Multi-threaded operation is possible, at additional memory expense, as is segmented operation, at additional I/O expense.</p>
<dl> 
<dt><b>Threaded operation</b></dt> 
<dd>Split the counting in to n almost-equally sized pieces. This uses an extra h MB (from <b>-P</b>) per thread.</dd>
</dl> <dl> 
<dt><b>-threads</b><i> n</i></dt> 
<dd>use <i>n</i> threads to build</dd>
</dl> <dl> 
<dt><b>Segmented, sequential operation</b></dt> 
<dd>Split the counting into pieces that will fit into no more than m MB of memory, or into n equal sized pieces. Each piece is computed sequentially, and the results are merged at the end. Only one of <b>-memory</b> and <b>-segments</b> is needed.</dd>
</dl> <dl> 
<dt><b>-memory</b><i> m</i></dt> 
<dd>use at most <i>m</i> MB of memory per segment</dd> 
<dt><b>-segments</b><i> n</i></dt> 
<dd>use <i>n</i> segments</dd>
</dl> <dl> 
<dt><b>Segmented, batched operation</b></dt> 
<dd>Same as sequential, except this allows each segment to be manually executed in parallel. Only one of <b>-memory</b> and <b>-segments</b> is needed. Also see the <i>EXAMPLE</i> section on this page.</dd>
</dl> <dl> 
<dt><b>-memory</b><i> m</i></dt> 
<dd>use at most <i>m</i> MB of memory per segment</dd> 
<dt><b>-segments</b><i> n</i></dt> 
<dd>use <i>n</i> segments</dd> 
<dt><b>-configbatch</b></dt> 
<dd>create the batches</dd> 
<dt><b>-countbatch</b><i> n</i></dt> 
<dd>run batch number <i>n</i></dd> 
<dt><b>-mergebatch</b></dt> 
<dd>merge the batches</dd>
</dl>
<p>Batched mode can run on the grid.</p>
<dl> 
<dt><b>-sge</b><i> jobname</i></dt> 
<dd>unique job name for this execution. <b>Meryl</b> will submit jobs with name mp<i>jobname</i>, nc<i>jobname</i>, nm<i>jobname</i>, for phases prepare, count and merge.</dd> 
<dt><b>-sgebuild</b><i> &quot;options&quot;</i></dt> 
 
<dt><b>-sgemerge</b><i> &quot;options&quot;</i></dt> 
<dd>any additional options to <b><a href="/docs/linux/man/1-qsub/">qsub</a></b>(1) (e.g., &quot;-p <b>-153</b> <b>-pe</b> thread 2 <b>-A</b> merylaccount&quot;) N.B. - <b>-N</b> will be ignored N.B. - be sure to quote the options</dd>
</dl> <dl> 
<dt><b>-M</b></dt> 
<dd>Given a list of tables, perform a math, logical or threshold operation. Unless specified, all operations take any number of databases. Math operations are:</dd>
</dl> <dl> 
<dt><b>min</b></dt> 
<dd>count is the minimum count for all databases. If the mer does NOT exist in all databases, the mer has a zero count, and is NOT in the output.</dd> 
<dt><b>minexist</b></dt> 
<dd>count is the minimum count for all databases that contain the mer</dd> 
<dt><b>max</b></dt> 
<dd>count is the maximum count for all databases</dd> 
<dt><b>add</b></dt> 
<dd>count is sum of the counts for all databases</dd> 
<dt><b>sub</b></dt> 
<dd>count is the first minus the second (binary only)</dd> 
<dt><b>abs</b></dt> 
<dd>count is the absolute value of the first minus the second (binary only)</dd>
</dl>
<p>Logical operations are:</p>
<dl> 
<dt><b>and</b></dt> 
<dd>outputs mer iff it exists in all databases</dd> 
<dt><b>nand</b></dt> 
<dd>outputs mer iff it exists in at least one, but not all, databases</dd> 
<dt><b>or</b></dt> 
<dd>outputs mer iff it exists in at least one database</dd> 
<dt><b>xor</b></dt> 
<dd>outputs mer iff it exists in an odd number of databases</dd>
</dl>
<p>Threshold operations are:</p>
<dl> 
<dt><b>lessthan</b><i> x</i></dt> 
<dd>outputs mer iff it has count &lt; x</dd> 
<dt><b>lessthanorequal</b><i> x</i></dt> 
<dd>outputs mer iff it has count &lt;= x</dd> 
<dt><b>greaterthan</b><i> x</i></dt> 
<dd>outputs mer iff it has count &gt; x</dd> 
<dt><b>greaterthanorequal</b><i> x</i></dt> 
<dd>outputs mer iff it has count &gt;= x</dd> 
<dt><b>equal</b><i> x</i></dt> 
<dd>outputs mer iff it has count == x</dd>
</dl>
<p>Threshold operations work on exactly one database.</p>
<dl> 
<dt><b>-s</b><i> tblprefix</i></dt> 
<dd>use <i>tblprefix</i> as a database</dd> 
<dt><b>-o</b><i> tblprefix</i></dt> 
<dd>create this output</dd> 
<dt><b>-v</b></dt> 
<dd>entertain the user</dd>
</dl> <dl> 
<dt><b>-D</b></dt> 
<dd>Dump table (not all of these work)</dd>
</dl> <dl> 
<dt><b>-Dd</b></dt> 
<dd>Dump a histogram of the distance between the same mers.</dd> 
<dt><b>-Dt</b></dt> 
<dd>Dump mers &gt;= a threshold. Use <b>-n</b> to specify the threshold.</dd> 
<dt><b>-Dc</b></dt> 
<dd>Count the number of mers, distinct mers and unique mers.</dd> 
<dt><b>-Dh</b></dt> 
<dd>Dump (to stdout) a histogram of mer counts.</dd> 
<dt><b>-s</b></dt> 
<dd>Read the count table from here (leave off the .mcdat or .mcidx).</dd>
</dl> <h2>EXAMPLE</h2> <h3>Batch creation of a table</h3>
<p>Initialize the compute with <b>-configbatch</b>, which needs all the build options. Execute all <b>-countbatch</b> jobs, then <b>-mergebatch</b> to complete.</p>
 <pre>meryl <b>-configbatch</b> <b>-B</b> [options] <b>-o</b> file
meryl <b>-countbatch</b> 0 <b>-o</b> file
meryl <b>-countbatch</b> 1 <b>-o</b> file
...
meryl <b>-countbatch</b> N <b>-o</b> file
meryl <b>-mergebatch</b> N <b>-o</b> file</pre>  <h2>SEE ALSO</h2>
<p><b>simple</b>(1), <b>mapMers</b>(1), <b>mapMers-depth</b>(1), <b>kmer-mask</b>(1)</p>
