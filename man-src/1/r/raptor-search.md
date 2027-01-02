---
title: "raptor-search(1)"
name: "raptor-search"
section: "1"
letter: "r"
url: "/docs/linux/man/1-raptor-search/"
description: "Raptor-search – A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences."
---

<p>Raptor-search – A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences.</p> <h2>SYNOPSIS</h2>
<pre><code>raptor search --index &lt;file&gt; --query &lt;file&gt; --output &lt;file&gt; [--threads &lt;number&gt;] [--quiet] [--error &lt;number&gt;|--threshold &lt;number&gt;] [--query_length &lt;number&gt;] [--tau &lt;number&gt;] [--pmax &lt;number&gt;] [--cache-thresholds]</code></pre><h2>DESCRIPTION</h2>
<p>Queries a Raptor index.</p> <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt><b>--index</b> (<i>std::filesystem::path</i>)</dt> 
<dd>Provide a valid path to an index. Parts: Without suffix _0</dd> 
<dt><b>--query</b> (<i>std::filesystem::path</i>)</dt> 
<dd>Provide a path to the query file. The input file must exist and read permissions must be granted. Valid file extensions are [embl,fasta,fa,fna,ffn,faa,frn,fas,fastq,fq,genbank,gb,gbk,sam], possibly followed by [bz2,gz,bgzf].</dd> 
<dt><b>--output</b> (<i>std::filesystem::path</i>)</dt> 
<dd>A valid path for the output file. Write permissions must be granted.</dd> 
<dt><b>--threads</b> (<i>unsigned 8 bit integer</i>)</dt> 
<dd>The number of threads to use. Default: 1. Value must be a positive integer.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Do not print time and memory usage.</dd>
</dl> <h3>Threshold method options</h3>
<p><b>If no option is set, --error 0 will be used as default.</b> <br/> Setting --query_length also skips validations associated with the query length, e.g., too long/short queries or a high variance in the query lengths. Notably, queries that are shorter than the window size result in undefined behavior.</p>
<dl> 
<dt><b>--error</b> (<i>unsigned 8 bit integer</i>)</dt> 
<dd>The number of errors. Mutually exclusive with --threshold. Default: 0. Value must be a positive integer or 0.</dd> 
<dt><b>--threshold</b> (<i>double</i>)</dt> 
<dd>Ratio of k-mers that need to be found for a hit to occur. Mutually exclusive with --error. Default: None. Value must be in range [0,1].</dd> 
<dt><b>--query_length</b> (<i>unsigned 64 bit integer</i>)</dt> 
<dd>The query length. Only influences the threshold when using --error. Enables skipping of the query length computation for both --error and --threshold. Default: Median of sequence lengths in query file.</dd>
</dl> <h3>Dynamic thresholding options</h3>
<p><b>These option have no effect when using --threshold or k-mer size == window size.</b> <br/> A higher threshold means that less, in the extreme case even false negative, results will be produced. <br/> A lower threshold means that more, possibly false positive, results will be produced.</p>
<dl> 
<dt><b>--tau</b> (<i>double</i>)</dt> 
<dd>The higher tau, the lower the threshold. Default: 0.9999. Value must be in range [0,1].</dd> 
<dt><b>--p_max</b> (<i>double</i>)</dt> 
<dd>The higher p_max, the lower the threshold. Default: 0.15. Value must be in range [0,1].</dd> 
<dt><b>--cache-thresholds</b></dt> 
<dd>Stores the computed thresholds with an unique name next to the index. In the next search call using this option, the stored thresholds are re-used. Two files are stored:</dd> 
<dt><b>threshold_*.bin</b>: Depends on query_length, window, kmer/shape, errors, and tau.</dt> 
 
<dt><b>correction_*.bin</b>: Depends on query_length, window, kmer/shape, p_max, and fpr.</dt> 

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
<p>raptor search --index raptor.index --query queries.fastq --output search.output</p>
<p>raptor search --index raptor.index --query queries.fastq --output search.output --threshold 0.7</p>
<p>raptor search --index raptor.index --query queries.fastq --output search.output --error 2</p>
<p>raptor search --index raptor.index --query queries.fastq --output search.output --error 2 --query_length 250</p> <h2>VERSION</h2>
<p><b>Last update: </b>Unavailable <br/> <b>Raptor-search version: </b>3.0.1 (commit unavailable) <br/> <b>Sharg version: </b>1.1.1 <br/> <b>SeqAn version: </b>3.4.0</p> <h2>URL</h2>
<p>https://github.com/seqan/raptor</p> <h2>LEGAL</h2>
<p><b>Raptor-search Copyright: </b>BSD 3-Clause License <br/> <b>Author: </b>Enrico Seiler <br/> <b>Contact: </b>enrico.seiler@fu-berlin.de <br/> <b>SeqAn Copyright: </b>2006-2023 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite: </b>Raptor: A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences; Enrico Seiler, Svenja Mehringer, Mitra Darvish, Etienne Turc, and Knut Reinert; iScience 2021 24 (7): 102782. doi: https://doi.org/10.1016/j.isci.2021.102782 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>
