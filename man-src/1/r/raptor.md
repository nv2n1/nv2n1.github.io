---
title: "raptor(1)"
name: "raptor"
section: "1"
letter: "r"
url: "/docs/linux/man/1-raptor/"
description: "Raptor – A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences."
---

<p>Raptor – A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences.</p> <h2>DESCRIPTION</h2>
<p>Raptor is a system for approximately searching many queries such as next-generation sequencing reads or transcripts in large collections of nucleotide sequences. Raptor uses winnowing minimizers to define a set of representative k-mers, an extension of the interleaved Bloom filters (IBFs) as a set membership data structure and probabilistic thresholding for minimizers. Our approach allows compression and partitioning of the IBF to enable the effective use of secondary memory.</p> <h2>SUBCOMMANDS</h2>
<p>This program must be invoked with one of the following subcommands: <br/> - <b>build</b> <br/> - <b>layout</b> <br/> - <b>prepare</b> <br/> - <b>search</b> <br/> - <b>upgrade</b></p>
<p>See the respective help page for further details (e.g. by calling Raptor build -h).</p>
<p>The following options below belong to the top-level parser and need to be specified <b>before</b> the subcommand key word. Every argument after the subcommand key word is passed on to the corresponding sub-parser.</p> <h2>OPTIONS</h2> <h3>Common options</h3>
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
</dl> <h2>VERSION</h2>
<p><b>Last update: </b>Unavailable <br/> <b>Raptor version: </b>3.0.1 (commit unavailable) <br/> <b>Sharg version: </b>1.1.1 <br/> <b>SeqAn version: </b>3.4.0</p> <h2>URL</h2>
<p>https://github.com/seqan/raptor</p> <h2>LEGAL</h2>
<p><b>Raptor Copyright: </b>BSD 3-Clause License <br/> <b>Author: </b>Enrico Seiler <br/> <b>Contact: </b>enrico.seiler@fu-berlin.de <br/> <b>SeqAn Copyright: </b>2006-2023 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite: </b>Raptor: A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences; Enrico Seiler, Svenja Mehringer, Mitra Darvish, Etienne Turc, and Knut Reinert; iScience 2021 24 (7): 102782. doi: https://doi.org/10.1016/j.isci.2021.102782 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>
