---
title: "lambda_indexer(1)"
name: "lambda_indexer"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lambda_indexer/"
description: "lambda_indexer – indexer for creating lambda-compatible databases"
---

<p>lambda_indexer – indexer for creating lambda-compatible databases</p> <h2>SYNOPSIS</h2>
<pre><code>lambda_indexer [OPTIONS] -d DATABASE.fasta</code></pre><h2>DESCRIPTION</h2>
<p>Lambda is a local aligner optimized for many query sequences and searches in protein space. It is compatible to BLAST, but much faster than BLAST and many other comparable tools.</p>
<p>Detailed information is available in the wiki: &lt;https://github.com/seqan/lambda/wiki&gt;</p>
<p>This is the indexer_binary for creating lambda-compatible databases.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>-hh</b>, <b>--full-help</b></dt> 
<dd>Display the help message with advanced options.</dd> 
<dt><b>--version-check</b> <i>BOOL</i></dt> 
<dd>Turn this option off to disable version update notifications of the application. One of <i>1</i>, <i>ON</i>, <i>TRUE</i>, <i>T</i>, <i>YES</i>, <i>0</i>, <i>OFF</i>, <i>FALSE</i>, <i>F</i>, and <i>NO</i>. Default: <i>1</i>.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>--copyright</b></dt> 
<dd>Display long copyright information.</dd> 
<dt><b>-v</b>, <b>--verbosity</b> <i>INTEGER</i></dt> 
<dd>Display more/less diagnostic output during operation: 0 [only errors]; 1 [default]; 2 [+run-time, options and statistics]. In range [0..2]. Default: <i>1</i>.</dd>
</dl> <h3>Input Options:</h3>
<dl> 
<dt><b>-d</b>, <b>--database</b> <i>INPUT_FILE</i></dt> 
<dd>Database sequences. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>-s</b>, <b>--segfile</b> <i>INPUT_FILE</i></dt> 
<dd>SEG intervals for database(optional). Valid filetype is: <i>.seg</i>.</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>-di</b>, <b>--db-index-type</b> <i>STRING</i></dt> 
<dd>Suffix array or full-text minute space. One of <i>sa</i> and <i>fm</i>. Default: <i>fm</i>.</dd> 
<dt><b>--truncate-ids</b> <i>STRING</i></dt> 
<dd>Truncate IDs at first whitespace. This saves a lot of space and is irrelevant for all LAMBDA output formats other than BLAST Pairwise (.m0). One of <i>on</i> and <i>off</i>. Default: <i>on</i>.</dd>
</dl> <h3>Alphabets and Translation:</h3>
<dl> 
<dt><b>-p</b>, <b>--program</b> <i>STRING</i></dt> 
<dd>Blast Operation Mode. One of <i>blastn</i>, <i>blastp</i>, <i>blastx</i>, <i>tblastn</i>, and <i>tblastx</i>. Default: <i>blastx</i>.</dd> 
<dt><b>-g</b>, <b>--genetic-code</b> <i>INTEGER</i></dt> 
<dd>The translation table to use (not for BlastN, BlastP). See https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi?mode=c for ids (default is generic). Default: <i>1</i>.</dd> 
<dt><b>-ar</b>, <b>--alphabet-reduction</b> <i>STRING</i></dt> 
<dd>Alphabet Reduction for seeding phase (ignored for BLASTN). One of <i>none</i> and <i>murphy10</i>. Default: <i>murphy10</i>.</dd>
</dl> <h3>Algorithm:</h3>
<dl> 
<dt><b>-a</b>, <b>--algorithm</b> <i>STRING</i></dt> 
<dd>Algorithm for SA construction (also used for FM; see Memory Requirements below!). One of <i>mergesort</i>, <i>quicksortbuckets</i>, <i>quicksort</i>, <i>radixsort</i>, and <i>skew7ext</i>. Default: <i>radixsort</i>.</dd> 
<dt><b>-t</b>, <b>--threads</b> <i>INTEGER</i></dt> 
<dd>number of threads to run concurrently (ignored if a == skew7ext).</dd> 
<dt><b>-td</b>, <b>--tmp-dir</b> <i>STRING</i></dt> 
<dd>temporary directory used by skew, defaults to working directory.</dd>
</dl> <h2>REMARKS</h2>
<p>Please see the wiki (&lt;https://github.com/seqan/lambda/wiki&gt;) for more information on which indexes to chose and which algorithms to pick.</p>
<p>Note that the indexes created are binary and not compatible between different CPU endiannesses. Also the on-disk format is still subject to change between Lambda versions.</p> <h2>LEGAL</h2>
<p><b>lambda_indexer Copyright:</b> 2013-2017 Hannes Hauswedell, released under the GNU GPL v3 (or later); 2016-2017 Knut Reinert and Freie Universität Berlin, released under the 3-clause-BSDL <br/> <b>SeqAn Copyright:</b> 2006-2026 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite:</b> Hauswedell et al (2014); doi: 10.1093/bioinformatics/btu439 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>
