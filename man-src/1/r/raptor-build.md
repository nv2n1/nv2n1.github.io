---
title: "raptor-build(1)"
name: "raptor-build"
section: "1"
letter: "r"
url: "/docs/linux/man/1-raptor-build/"
description: "Raptor-build – A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences."
---

<p>Raptor-build – A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences.</p> <h2>SYNOPSIS</h2>
<pre><code>raptor build --input &lt;file&gt; --output &lt;file&gt; [--threads &lt;number&gt;] [--quiet] [--kmer &lt;number&gt;|--shape &lt;01-pattern&gt;] [--window &lt;number&gt;] [--fpr &lt;number&gt;] [--hash &lt;number&gt;] [--parts &lt;number&gt;] [--compressed]</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a Raptor index.</p>
<p>The input may be a layout file from <b>raptor layout</b>, a list of minimiser files produced from <b>raptor prepare</b>, or a file with a list of files to process.</p> <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt><b>--input</b> (<i>std::filesystem::path</i>)</dt> 
<dd>A layout file from <b>raptor layout</b>, or a file containing file names. The file must contain at least one file path per line, with multiple paths being separated by a whitespace. Each line in the file corresponds to one bin. Valid extensions for the paths in the file are [minimiser] when using preprocessed input from <b>raptor prepare</b>, and [embl,fasta,fa,fna,ffn,faa,frn,fas,fastq,fq,genbank,gb,gbk,sam], possibly followed by [bz2,gz,bgzf]. The input file must exist and read permissions must be granted.</dd> 
<dt><b>--output</b> (<i>std::filesystem::path</i>)</dt> 
<dd>A valid path for the output file. Write permissions must be granted.</dd> 
<dt><b>--threads</b> (<i>unsigned 8 bit integer</i>)</dt> 
<dd>The number of threads to use. Default: 1. Value must be a positive integer.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Do not print time and memory usage.</dd>
</dl> <h3>k-mer options</h3>
<dl> 
<dt><b>--kmer</b> (<i>unsigned 8 bit integer</i>)</dt> 
<dd>The k-mer size. Default: 20, or read from layout file. Value must be in range [1,32].</dd> 
<dt><b>--window</b> (<i>unsigned 32 bit integer</i>)</dt> 
<dd>The window size. Default: k-mer size. Value must be a positive integer.</dd> 
<dt><b>--shape</b> (<i>std::string</i>)</dt> 
<dd>The shape to use for k-mers. Mutually exclusive with --kmer. Parsed from right to left. Default: 11111111111111111111 (a k-mer of size 20), or read from layout file. Value must match the pattern '[01]+'.</dd>
</dl> <h3>Index options</h3>
<dl> 
<dt><b>--fpr</b> (<i>double</i>)</dt> 
<dd>The false positive rate. Default: 0.050000, or read from layout file. Value must be in range [0.000000,1.000000].</dd> 
<dt><b>--hash</b> (<i>unsigned 64 bit integer</i>)</dt> 
<dd>The number of hash functions to use. Default: 2, or read from layout file. Value must be in range [1,5].</dd> 
<dt><b>--parts</b> (<i>unsigned 8 bit integer</i>)</dt> 
<dd>Splits the index in this many parts. Not available for the HIBF. Default: 1. Value must be a power of two.</dd> 
<dt><b>--compressed</b></dt> 
<dd>Build a compressed index.</dd>
</dl> <h3>Common options</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Prints the help page.</dd> 
<dt><b>-hh</b>, <b>--advanced-help</b></dt> 
<dd>Prints the help page including advanced options.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints the version information.</dd> 
<dt><b>--copyright</b></dt> 
<dd>Prints the copyright/license information.</dd> 
<dt><b>--export-help</b> (std::string)</dt> 
<dd>Export the help page information. Value must be one of [html, man, ctd, cwl].</dd>
</dl> <h2>EXAMPLES</h2>
<p>raptor build --input bins.list --kmer 19 --window 23 --fpr 0.05 --output raptor.index</p>
<p>raptor build --input bins.list --shape 11011 --window 8 --output raptor.index</p>
<p>raptor build --input bins.list --kmer 32 --window 32 --hash 3 --parts 4 --output raptor.index</p>
<p>raptor build --input minimiser.list --fpr 0.05 --output raptor.index</p>
<p>raptor build --input raptor.layout --output raptor.index</p>
<p>raptor build --input raptor.layout --fpr 0.05 --output raptor.index</p> <h2>VERSION</h2>
<p><b>Last update: </b>Unavailable <br/> <b>Raptor-build version: </b>3.0.1 (commit unavailable) <br/> <b>Sharg version: </b>1.1.1 <br/> <b>SeqAn version: </b>3.4.0</p> <h2>URL</h2>
<p>https://github.com/seqan/raptor</p> <h2>LEGAL</h2>
<p><b>Raptor-build Copyright: </b>BSD 3-Clause License <br/> <b>Author: </b>Enrico Seiler <br/> <b>Contact: </b>enrico.seiler@fu-berlin.de <br/> <b>SeqAn Copyright: </b>2006-2023 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite: </b>Raptor: A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences; Enrico Seiler, Svenja Mehringer, Mitra Darvish, Etienne Turc, and Knut Reinert; iScience 2021 24 (7): 102782. doi: https://doi.org/10.1016/j.isci.2021.102782 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>
