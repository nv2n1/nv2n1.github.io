---
title: "lambda2-mkindexp(1)"
name: "lambda2-mkindexp"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lambda2-mkindexp/"
description: "lambda2_mkindexp – the Local Aligner for Massive Biological DatA"
---

<p>lambda2_mkindexp – the Local Aligner for Massive Biological DatA</p> <h2>SYNOPSIS</h2>
<pre><code>lambda2 mkindexp [OPTIONS] -d DATABASE.fasta [-i INDEX.lambda]</code></pre><h2>DESCRIPTION</h2>
<p>Lambda is a local aligner optimized for many query sequences and searches in protein space. It is compatible to BLAST, but much faster than BLAST and many other comparable tools.</p>
<p>Detailed information is available in the wiki: &lt;https://github.com/seqan/lambda/wiki&gt;</p>
<p>This is the indexer_binary for creating lambda-compatible databases.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>-hh</b>, <b>--full-help</b></dt> 
<dd>Display the help message with advanced options.</dd> 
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
<dt><b>-m</b>, <b>--acc-tax-map</b> <i>INPUT_FILE</i></dt> 
<dd>An NCBI or UniProt accession-to-taxid mapping file. Download from ftp://ftp.ncbi.nlm.nih.gov/pub/taxonomy/accession2taxid/ or ftp://ftp.uniprot.org/pub/databases/uniprot/current_release/knowledgebase/idmapping/ . Valid filetypes are: <i>.dat[.*]</i> and <i>.accession2taxid[.*]</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>-x</b>, <b>--tax-dump-dir</b> <i>INPUT_DIRECTORY</i></dt> 
<dd>A directory that contains nodes.dmp and names.dmp; unzipped from ftp://ftp.ncbi.nlm.nih.gov/pub/taxonomy/taxdump.tar.gz</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>-i</b>, <b>--index</b> <i>OUTPUT_DIRECTORY</i></dt> 
<dd>The output directory for the index files (defaults to &quot;DATABASE.lambda&quot;). Valid filetype is: <i>.lambda</i>.</dd> 
<dt><b>--db-index-type</b> <i>STRING</i></dt> 
<dd>Suffix array or full-text minute space. One of <i>fm</i> and <i>bifm</i>. Default: <i>fm</i>.</dd> 
<dt><b>--truncate-ids</b> <i>BOOL</i></dt> 
<dd>Truncate IDs at first whitespace. This saves a lot of space and is irrelevant for all LAMBDA output formats other than BLAST Pairwise (.m0). One of <i>1</i>, <i>ON</i>, <i>TRUE</i>, <i>T</i>, <i>YES</i>, <i>0</i>, <i>OFF</i>, <i>FALSE</i>, <i>F</i>, and <i>NO</i>. Default: <i>on</i>.</dd>
</dl> <h3>Alphabets and Translation:</h3>
<dl> 
<dt><b>-a</b>, <b>--input-alphabet</b> <i>STRING</i></dt> 
<dd>Alphabet of the database sequences (specify to override auto-detection); if input is Dna, it will be translated. One of <i>auto</i>, <i>dna5</i>, and <i>aminoacid</i>. Default: <i>auto</i>.</dd> 
<dt><b>-g</b>, <b>--genetic-code</b> <i>INTEGER</i></dt> 
<dd>The translation table to use if input is Dna. See https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi?mode=c for ids (default is generic). Default: <i>1</i>.</dd> 
<dt><b>-r</b>, <b>--alphabet-reduction</b> <i>STRING</i></dt> 
<dd>Alphabet Reduction for seeding phase. One of <i>none</i> and <i>murphy10</i>. Default: <i>murphy10</i>.</dd>
</dl> <h3>Algorithm:</h3>
<dl> 
<dt><b>--algorithm</b> <i>STRING</i></dt> 
<dd>Algorithm for SA construction (also used for FM; see Memory Requirements below!). One of <i>mergesort</i>, <i>quicksortbuckets</i>, <i>quicksort</i>, <i>radixsort</i>, and <i>skew7ext</i>. Default: <i>radixsort</i>.</dd> 
<dt><b>-t</b>, <b>--threads</b> <i>INTEGER</i></dt> 
<dd>number of threads to run concurrently. Default: autodetected.</dd> 
<dt><b>--tmp-dir</b> <i>OUTPUT_DIRECTORY</i></dt> 
<dd>temporary directory used by skew, defaults to working directory.</dd>
</dl> <h2>REMARKS</h2>
<p>Please see the wiki (&lt;https://github.com/seqan/lambda/wiki&gt;) for more information on which indexes to chose and which algorithms to pick.</p>
<p>Note that the indexes created are binary and not compatible between different CPU endiannesses. Also the on-disk format is still subject to change between Lambda versions.</p> <h2>LEGAL</h2>
<p><b>lambda2 mkindexp Copyright:</b> 2013-2019 Hannes Hauswedell, released under the GNU AGPL v3 (or later); 2016-2019 Knut Reinert and Freie Universität Berlin, released under the 3-clause-BSDL <br/> <b>SeqAn Copyright:</b> 2006-2026 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite:</b> Hauswedell et al (2014); doi: 10.1093/bioinformatics/btu439 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>
