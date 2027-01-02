---
title: "raptor-upgrade(1)"
name: "raptor-upgrade"
section: "1"
letter: "r"
url: "/docs/linux/man/1-raptor-upgrade/"
description: "Raptor-upgrade – A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences."
---

<p>Raptor-upgrade – A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences.</p> <h2>SYNOPSIS</h2>
<pre><code>raptor upgrade --input &lt;file&gt; --output &lt;file&gt; [--fpr &lt;number&gt;|--bins &lt;file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Upgrades a Raptor index created with Raptor 2.0 to be compatible with Raptor 3.0.</p>
<p>The only new parameter need is the false positive rate. The false positive rate affects the search results. This can be done in three different ways:</p>
<p><b>1)</b> Pass the false positive rate via --fpr.</p>
<p><b>2)</b> The false positive rate can be automatically determined if the paths of the files used to build the index are still available.</p>
<p><b>3)</b> Pass a file containing the path to the original files, one line per file. The false positive rate can then be automatically determined. The order of the files does not matter. The file with the most k-mers will determine the false positive rate.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--fpr</b> (<i>double</i>)</dt> 
<dd>The false positive rate. Mutually exclusive with --bins. Default: None. Value must be in range [0.000000,1.000000].</dd> 
<dt><b>--bins</b> (<i>std::filesystem::path</i>)</dt> 
<dd>File containing one file per line per bin. Mutually exclusive with --fpr. Default: None. The input file must exist and read permissions must be granted.</dd> 
<dt><b>--input</b> (<i>std::filesystem::path</i>)</dt> 
<dd>The index to upgrade. Parts: Without suffix _0</dd> 
<dt><b>--output</b> (<i>std::filesystem::path</i>)</dt> 
<dd>Path to new index.</dd>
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
<p>raptor upgrade --input old.index --output new.index</p>
<p>raptor upgrade --input old.index --output new.index --fpr 0.05</p>
<p>raptor upgrade --input old.index --output new.index --bins bins.list</p> <h2>VERSION</h2>
<p><b>Last update: </b>Unavailable <br/> <b>Raptor-upgrade version: </b>3.0.1 (commit unavailable) <br/> <b>Sharg version: </b>1.1.1 <br/> <b>SeqAn version: </b>3.4.0</p> <h2>URL</h2>
<p>https://github.com/seqan/raptor</p> <h2>LEGAL</h2>
<p><b>Raptor-upgrade Copyright: </b>BSD 3-Clause License <br/> <b>Author: </b>Enrico Seiler <br/> <b>Contact: </b>enrico.seiler@fu-berlin.de <br/> <b>SeqAn Copyright: </b>2006-2023 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite: </b>Raptor: A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences; Enrico Seiler, Svenja Mehringer, Mitra Darvish, Etienne Turc, and Knut Reinert; iScience 2021 24 (7): 102782. doi: https://doi.org/10.1016/j.isci.2021.102782 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>
