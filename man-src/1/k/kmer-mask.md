---
title: "kmer-mask(1)"
name: "kmer-mask"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmer-mask/"
description: "kmer-mask – mask and filter set of nucleotide sequences by kmer content"
---

<p>kmer-mask – mask and filter set of nucleotide sequences by kmer content</p> <h2>SYNOPSIS</h2>
<pre><code>kmer-mask {-novel|-confirmed} [-mdb mer-database] [-ms mer-size] [-edb exist-database] [-m min-size] [-e extend-size] [-lowthreshold l] [-highthreshold h] [-t threads] [-v] [-h histogram] [-promote|-demote|-discard] -1 in.1.fastq [-2 in.2.fastq] -o output-prefix</code></pre><h2>DESCRIPTION</h2>
<p>Mask and filter set of sequences (presumed to be reads) by kmer content. Masking can be done to retain novel sequence not in the database, or to retain confirmed sequence present in the database. Filtering will segregate sequences fully, partially or not masked.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-mdb</b><i> mer-database</i></dt> 
<dd>load masking kmers from <b>meryl</b>(1) <i>mer-database</i></dd> 
<dt><b>-ms</b><i> mer-size</i></dt> 
 
<dt><b>-edb</b><i> exist-database</i></dt> 
<dd>save masking kmers to an <b>existDB</b>(1) file <i>exist-database</i> for faster restarts</dd> 
<dt><b>-1</b><i> in.1.fastq</i></dt> 
 
<dt><b>-2</b><i> in.2.fastq</i></dt> 
<dd>input reads files in fastq, fastq.gz, fastq.bz2 or fastq.xz format. The second is optional, but messes up the output classification if not present.</dd> 
<dt><b>-o</b><i> out</i></dt> 

</dl>
<p>prefix for output reads</p><dl> 
<dt><i>out</i>.fullymasked.[12].fastq</dt> 
<dd>reads with below 'lowthreshold' bases retained</dd> 
<dt><i>out</i>.partiallymasked.[12].fastq</dt> 
<dd>reads in between</dd> 
<dt><i>out</i>.retained.[12].fastq</dt> 
<dd>reads with more than 'hightreshold' bases retained</dd> 
<dt><i>out</i>.discarded.[12].fastq</dt> 
<dd>reads with conflicting status</dd>
</dl> <dl> 
<dt><b>-m</b><i> min-size</i></dt> 
<dd>ignore database hits below this many consecutive kmers (0)</dd> 
<dt><b>-e</b><i> extend-size</i></dt> 
<dd>extend database hits across this many missing kmers (0)</dd> 
<dt><b>-novel</b></dt> 
<dd>RETAIN novel sequence not present in the database</dd> 
<dt><b>-confirmed</b></dt> 
<dd>RETAIN confirmed sequence present in the database</dd> 
<dt><b>-promote</b></dt> 
<dd>promote the lesser RETAINED read to the status of the more RETAINED read read1=fullymasked and read2=partiallymasked -&gt; both are partiallymasked</dd> 
<dt><b>-demote</b></dt> 
<dd>demote the more RETAINED read to the status of the lesser RETAINED read read1=fullymasked and read2=partiallymasked -&gt; both are fullymasked</dd> 
<dt><b>-discard</b></dt> 
<dd>discard pairs with conflicting status (DEFAULT) read1=fullymasked and read2=partiallymasked -&gt; both are discarded</dd>
</dl> <h3>stats on stderr, number of sequences with amount RETAINED:</h3>
<dl> 
<dt><b>-lowthreshold</b><i> t</i></dt> 
<dd>(0.3333)</dd> 
<dt><b>-highthreshold</b><i> t</i></dt> 
<dd>(0.6667)</dd> 
<dt><b>-h</b><i> histogram</i></dt> 
<dd>write a histogram of the amount of sequence RETAINED</dd> 
<dt><b>-t</b><i> t</i></dt> 
<dd>use <i>t</i> compute threads</dd> 
<dt><b>-v</b></dt> 
<dd>show progress</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>meryl</b>(1) <b>existDB</b>(1)</p>
