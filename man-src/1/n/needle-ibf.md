---
title: "needle-ibf(1)"
name: "needle-ibf"
section: "1"
letter: "n"
url: "/docs/linux/man/1-needle-ibf/"
description: "needle-ibf – Constructs the Needle index."
---

<p>needle-ibf – Constructs the Needle index.</p> <h2>POSITIONAL ARGUMENTS</h2>
<dl> 
<dt><b>ARGUMENT-1</b> (<i>List</i> of <i>std::filesystem::path</i>)</dt> 
<dd>Please provide at least one sequence file OR provide one file containing all sequence files with the extension '.lst'. Default: [].</dd>
</dl> <h2>OPTIONS</h2> <h3>Basic options:</h3>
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
<dd>Export the help page information. Value must be one of [html, man].</dd> 
<dt><b>-k</b>, <b>--kmer</b> (<i>unsigned 8 bit integer</i>)</dt> 
<dd>Define k-mer size for the minimisers. Default: 20. Default: 20.</dd> 
<dt><b>-w</b>, <b>--window</b> (<i>unsigned 32 bit integer</i>)</dt> 
<dd>Define window size for the minimisers. Default: 60. Default: 0.</dd> 
<dt><b>--shape</b> (<i>unsigned 64 bit integer</i>)</dt> 
<dd>Define a shape for the minimisers by the decimal of a bitvector, where 0 symbolizes a position to be ignored, 1 a position considered. Default: ungapped. Default: 0.</dd> 
<dt><b>--seed</b> (<i>unsigned 64 bit integer</i>)</dt> 
<dd>Define seed for the minimisers. Default: 0.</dd> 
<dt><b>-o</b>, <b>--out</b> (<i>std::filesystem::path</i>)</dt> 
<dd>Directory, where output files should be saved. Default: &quot;./&quot;.</dd> 
<dt><b>-t</b>, <b>--threads</b> (<i>unsigned 8 bit integer</i>)</dt> 
<dd>Number of threads to use. Default: 1. Default: 1.</dd> 
<dt><b>-c</b>, <b>--compressed</b></dt> 
<dd>If c is set, the IBFS are compressed. Default: Not compressed.</dd> 
<dt><b>-f</b>, <b>--fpr</b> (<i>List</i> of <i>double</i>)</dt> 
<dd>List of bin false positive rate per expression level. If only one is given, then that fpr is used for all expression levels. Default: [].</dd> 
<dt><b>-e</b>, <b>--expression_thresholds</b> (<i>List</i> of <i>unsigned 16 bit integer</i>)</dt> 
<dd>Which expression thresholds should be used for constructing the IBFs. Default: [].</dd> 
<dt><b>-l</b>, <b>--number_expression_thresholds</b> (<i>unsigned 8 bit integer</i>)</dt> 
<dd>Number of expression thresholds. Can be set alternatively to expression_thresholds, then the expression thresholds are determined automatically. Default: 0.</dd> 
<dt><b>-n</b>, <b>--hash</b> (<i>unsigned 64 bit integer</i>)</dt> 
<dd>Number of hash functions that should be used when constructing one IBF. Default: 1.</dd> 
<dt><b>--include</b> (<i>std::filesystem::path</i>)</dt> 
<dd>Sequence file containing minimizers, only those minimizers will be considered. Default: &quot;&quot;.</dd> 
<dt><b>--exclude</b> (<i>std::filesystem::path</i>)</dt> 
<dd>Sequence file containing minimizers that should not be stored. Default: &quot;&quot;.</dd> 
<dt><b>--samples</b> (<i>List</i> of <i>signed 32 bit integer</i>)</dt> 
<dd>Define which samples belong together, sum has to be equal to number of sequence files. Default: Every sequence file is one sample from one experiment. Default: [].</dd> 
<dt><b>-p</b>, <b>--paired</b></dt> 
<dd>If set, experiments are paired. Default: Not paired.</dd> 
<dt><b>--cutoff</b> (<i>List</i> of <i>unsigned 8 bit integer</i>)</dt> 
<dd>Define for each sample, what number of found minimisers should be considered the result of a sequencing error and therefore be ignored. Default: Every sample has anautomatically generated cutoff, which is based on the file size. Default: [].</dd> 
<dt><b>--experiment-names</b> (<i>bool</i>)</dt> 
<dd>If set, names of the experiments are stored in a txt file. Default: 0.</dd> 
<dt><b>--levels-by-genome</b> (<i>std::filesystem::path</i>)</dt> 
<dd>Sequence file containing minimizers, only those minimizers will be considered for determining the expression thresholds. Default: &quot;&quot;.</dd> 
<dt><b>--ram</b></dt> 
<dd>If ram is set and multiple threads are used, the multithreading is more RAM friendly at the cost of being slower.</dd>
</dl> <h2>VERSION</h2>
<p><b>Last update: </b>2024-11-07 <br/> <b>needle-ibf version: </b>1.0.3 <br/> <b>SeqAn version: </b>3.4.0</p> <h2>URL</h2>
<p>https://github.com/seqan/needle</p> <h2>LEGAL</h2>
<p><b>needle-ibf Copyright: </b>BSD 3-Clause License <br/> <b>Author: </b>Mitra Darvish <br/> <b>SeqAn Copyright: </b>2006-2025 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite: </b>Needle: a fast and space-efficient prefilter for estimating the quantification of very large collections of expression experiments; Mitra Darvish, Enrico Seiler, Svenja Mehringer, René Rahn, and Knut Reinert; Bioinformatics, Volume 38, Issue 17, 1 September 2022, Pages 4100-4108. doi: https://doi.org/10.1093/bioinformatics/btac492 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>
