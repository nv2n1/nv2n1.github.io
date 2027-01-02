---
title: "needle-estimate(1)"
name: "needle-estimate"
section: "1"
letter: "n"
url: "/docs/linux/man/1-needle-estimate/"
description: "needle-estimate – Estimate expression value of transcript based on the Needle index."
---

<p>needle-estimate – Estimate expression value of transcript based on the Needle index.</p> <h2>POSITIONAL ARGUMENTS</h2>
<dl> 
<dt><b>ARGUMENT-1</b> (<i>std::filesystem::path</i>)</dt> 
<dd>Please provide a sequence file.</dd>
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
<dt><b>-i</b>, <b>--in</b> (<i>std::filesystem::path</i>)</dt> 
<dd>Directory where input files can be found. Default: &quot;./&quot;.</dd> 
<dt><b>-o</b>, <b>--out</b> (<i>std::filesystem::path</i>)</dt> 
<dd>Directory, where output files should be saved. Default: &quot;expressions.out&quot;.</dd> 
<dt><b>-t</b>, <b>--threads</b> (<i>unsigned 8 bit integer</i>)</dt> 
<dd>Number of threads to use. Default: 1. Default: 1.</dd> 
<dt><b>-m</b>, <b>--normalization-mode</b></dt> 
<dd>Set, if normalization is wanted. Normalization is achieved bydividing the expression value with the expression threshold of the first ibf. Only make sense if every bin has its own expression thresholds (which is the case if expression thresholds were generated automatically).Default: False.</dd>
</dl> <h2>VERSION</h2>
<p><b>Last update: </b>2024-11-07 <br/> <b>needle-estimate version: </b>1.0.3 <br/> <b>SeqAn version: </b>3.4.0</p> <h2>URL</h2>
<p>https://github.com/seqan/needle</p> <h2>LEGAL</h2>
<p><b>needle-estimate Copyright: </b>BSD 3-Clause License <br/> <b>Author: </b>Mitra Darvish <br/> <b>SeqAn Copyright: </b>2006-2025 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite: </b>Needle: a fast and space-efficient prefilter for estimating the quantification of very large collections of expression experiments; Mitra Darvish, Enrico Seiler, Svenja Mehringer, René Rahn, and Knut Reinert; Bioinformatics, Volume 38, Issue 17, 1 September 2022, Pages 4100-4108. doi: https://doi.org/10.1093/bioinformatics/btac492 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>
