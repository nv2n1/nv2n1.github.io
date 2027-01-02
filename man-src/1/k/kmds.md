---
title: "kmds(1)"
name: "kmds"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmds/"
description: "kmds – control for population structure"
---

<p>kmds – control for population structure</p> <h2>DESCRIPTION</h2>
<p>Control for population structure. Filter kmers and create a matrix representing population structure.</p>
<p>This program belongs to seer(1) (Sequence Element (kmer) Enrichment Analysis).</p> <h2>OPTIONS</h2>
<p>1) filter and subsample with <b>--no_mds</b> and <b>--size</b></p>
<p>2) combine, and do metric multidimensional scaling with <b>--mds_concat</b></p> <h3>Required options:</h3>
<dl> 
<dt><b>-k</b> [ <b>--kmers</b> ] arg</dt> 
<dd>dsm kmer output file</dd> 
<dt><b>-p</b> [ <b>--pheno</b> ] arg</dt> 
<dd>.pheno metadata</dd>
</dl> <h3>MDS options:</h3>
<dl> 
<dt><b>-o</b> [ <b>--output</b> ] arg</dt> 
<dd>output prefix for new dsm file</dd> 
<dt><b>--no_mds</b></dt> 
<dd>do not perform MDS; output subsampled matrix instead</dd> 
<dt><b>--write_distances</b></dt> 
<dd>write csv of distance matrix</dd> 
<dt><b>--mds_concat</b> arg</dt> 
<dd>list of subsampled matrices to use in MDS. Performs only MDS; implies <b>--no_filtering</b></dd> 
<dt><b>--pc</b> arg (=3)</dt> 
<dd>number of principal coordinates to output</dd> 
<dt><b>--size</b> arg (=1000000)</dt> 
<dd>number of kmers to use in MDS</dd> 
<dt><b>--threads</b> arg (=1)</dt> 
<dd>number of threads. Suggested: 4</dd>
</dl> <h3>Filtering options:</h3>
<dl> 
<dt><b>--no_filtering</b></dt> 
<dd>turn off all filtering and do not output new kmer file</dd> 
<dt><b>--max_length</b> arg (=100)</dt> 
<dd>maximum kmer length</dd> 
<dt><b>--maf</b> arg (=0.01)</dt> 
<dd>minimum kmer frequency</dd> 
<dt><b>--min_words</b> arg</dt> 
<dd>minimum kmer occurrences. Overrides <b>--maf</b></dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>prints version and exits</dd> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>full help message</dd>
</dl> <h2>EXAMPLE</h2>
<p>Filter kmers and create a matrix representing population structure with kmds</p>
<dl> 
 
<dd>kmds -k dsm_input.txt.gz --pheno metadata.pheno -o filtered</dd>
</dl>
<p>To spread this process out, run the following command on each dsm file</p>
<dl> 
 
<dd>kmds -k dsm_input.txt.gz --pheno metadata.pheno --no_mds --size 10000</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
