---
title: "raptor-prepare(1)"
name: "raptor-prepare"
section: "1"
letter: "r"
url: "/docs/linux/man/1-raptor-prepare/"
description: "Raptor-prepare – A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences."
---

<p>Raptor-prepare – A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences.</p> <h2>SYNOPSIS</h2>
<pre><code>raptor prepare --input &lt;file&gt; --output &lt;directory&gt; [--threads &lt;number&gt;] [--quiet] [--kmer &lt;number&gt;|--shape &lt;01-pattern&gt;] [--window &lt;number&gt;] [--kmer-count-cutoff &lt;number&gt;|--use-filesize-dependent-cutoff]</code></pre><h2>DESCRIPTION</h2>
<p>Computes minimisers for the use with <b>raptor layout</b> and <b>raptor build</b>.</p>
<p>Can continue where it left off after a crash or in multiple runs.</p> <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt><b>--input</b> (<i>std::filesystem::path</i>)</dt> 
<dd>File containing file names. The file must contain at least one file path per line, with multiple paths being separated by a whitespace. Each line in the file corresponds to one bin. Valid extensions for the paths in the file are [minimiser] when using preprocessed input from <b>raptor prepare</b>, and [embl,fasta,fa,fna,ffn,faa,frn,fas,fastq,fq,genbank,gb,gbk,sam], possibly followed by [bz2,gz,bgzf]. The input file must exist and read permissions must be granted.</dd> 
<dt><b>--output</b> (<i>std::filesystem::path</i>)</dt> 
<dd>A valid path for the output directory.</dd> 
<dt>Will create a <b>minimiser.list</b> inside the output directory. This file contains a list of generated minimiser files, in the same order as the input.</dt> 
 
<dt><b>When you manually delete a .in_progress file, also delete the corresponding .header and .minimiser file!</b></dt> 
 
<dt>Created output files for each file:</dt> 
 
<dt><b>*.header</b>: Contains the shape, window size, cutoff and minimiser count.</dt> 
 
<dt><b>*.minimiser</b>: Contains binary minimiser values, one minimiser per line.</dt> 
 
<dt><b>*.in_progress</b>: Temporary file to track process. Deleted after finishing computation.</dt> 
 
<dt><b>--threads</b> (<i>unsigned 8 bit integer</i>)</dt> 
<dd>The number of threads to use. Default: 1. Value must be a positive integer.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Do not print time and memory usage.</dd>
</dl> <h3>k-mer options</h3>
<dl> 
<dt><b>--kmer</b> (<i>unsigned 8 bit integer</i>)</dt> 
<dd>The k-mer size. Default: 20. Value must be in range [1,32].</dd> 
<dt><b>--window</b> (<i>unsigned 32 bit integer</i>)</dt> 
<dd>The window size. Default: k-mer size. Value must be a positive integer.</dd> 
<dt><b>--shape</b> (<i>std::string</i>)</dt> 
<dd>The shape to use for k-mers. Mutually exclusive with --kmer. Parsed from right to left. Default: 11111111111111111111 (a k-mer of size 20). Value must match the pattern '[01]+'.</dd>
</dl> <h3>Processing options</h3>
<dl> 
<dt><b>--kmer-count-cutoff</b> (<i>unsigned 8 bit integer</i>)</dt> 
<dd>Only store k-mers with at least (&gt;=) x occurrences. Mutually exclusive with --use-filesize-dependent-cutoff. Default: 1. Value must be in range [1,254].</dd> 
<dt><b>--use-filesize-dependent-cutoff</b></dt> 
<dd>Apply cutoffs from Mantis(Pandey et al., 2018). Mutually exclusive with --kmer-count-cutoff.</dd>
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
<p>raptor prepare --input bins.list --output some_directory --kmer 20 --window 24</p>
<p>raptor prepare --input bins.list --output some_directory --kmer-count-cutoff 2</p>
<p>raptor prepare --input bins.list --output some_directory --use-filesize-dependent-cutoff</p> <h2>VERSION</h2>
<p><b>Last update: </b>Unavailable <br/> <b>Raptor-prepare version: </b>3.0.1 (commit unavailable) <br/> <b>Sharg version: </b>1.1.1 <br/> <b>SeqAn version: </b>3.4.0</p> <h2>URL</h2>
<p>https://github.com/seqan/raptor</p> <h2>LEGAL</h2>
<p><b>Raptor-prepare Copyright: </b>BSD 3-Clause License <br/> <b>Author: </b>Enrico Seiler <br/> <b>Contact: </b>enrico.seiler@fu-berlin.de <br/> <b>SeqAn Copyright: </b>2006-2023 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite: </b>Raptor: A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences; Enrico Seiler, Svenja Mehringer, Mitra Darvish, Etienne Turc, and Knut Reinert; iScience 2021 24 (7): 102782. doi: https://doi.org/10.1016/j.isci.2021.102782 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>
