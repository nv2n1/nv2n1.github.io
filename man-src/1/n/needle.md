---
title: "needle(1)"
name: "needle"
section: "1"
letter: "n"
url: "/docs/linux/man/1-needle/"
description: "needle –"
---

<p>needle –</p> <h2>DESCRIPTION</h2>
<p>Needle allows you to build an Interleaved Bloom Filter (IBF) with the command ibf or estimate the expression of transcripts with the command estimate.</p> <h2>SUBCOMMANDS</h2>
<p>This program must be invoked with one of the following subcommands: <br/> - <b>count</b> <br/> - <b>delete</b> <br/> - <b>estimate</b> <br/> - <b>genome</b> <br/> - <b>ibf</b> <br/> - <b>ibfmin</b> <br/> - <b>insert</b> <br/> - <b>insertmin</b> <br/> - <b>minimiser</b></p>
<p>See the respective help page for further details (e.g. by calling needle count -h).</p>
<p>The following options below belong to the top-level parser and need to be specified <b>before</b> the subcommand key word. Every argument after the subcommand key word is passed on to the corresponding sub-parser.</p> <h2>OPTIONS</h2> <h3>Basic options:</h3>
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
</dl> <h2>VERSION</h2>
<p><b>Last update: </b>2024-11-07 <br/> <b>needle version: </b>1.0.3 <br/> <b>SeqAn version: </b>3.4.0</p> <h2>URL</h2>
<p>https://github.com/seqan/needle</p> <h2>LEGAL</h2>
<p><b>needle Copyright: </b>BSD 3-Clause License <br/> <b>Author: </b>Mitra Darvish <br/> <b>SeqAn Copyright: </b>2006-2025 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite: </b>Needle: a fast and space-efficient prefilter for estimating the quantification of very large collections of expression experiments; Mitra Darvish, Enrico Seiler, Svenja Mehringer, René Rahn, and Knut Reinert; Bioinformatics, Volume 38, Issue 17, 1 September 2022, Pages 4100-4108. doi: https://doi.org/10.1093/bioinformatics/btac492 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>
