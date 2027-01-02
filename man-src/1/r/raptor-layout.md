---
title: "raptor-layout(1)"
name: "raptor-layout"
section: "1"
letter: "r"
url: "/docs/linux/man/1-raptor-layout/"
description: "Raptor-layout – A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences."
---

<p>Raptor-layout – A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences.</p> <h2>DESCRIPTION</h2>
<p>Computes an HIBF layout that tries to minimize the disk space consumption of the resulting index. The space is estimated using a k-mer count per user bin which represents the potential denisity in a technical bin in an interleaved Bloom filter. You can pass the resulting layout to raptor (https://github.com/seqan/raptor) to build the index and conduct queries.</p> <h2>OPTIONS</h2> <h3>Main options:</h3>
<dl> 
<dt><b>--input-file</b> (<i>std::filesystem::path</i>)</dt> 
<dd>The input must be a file containing paths to sequence data you wish to estimate; one filepath per line. If your file contains auxiliary information (e.g. species IDs), your file must be tab-separated.</dd> 
<dt>Example file:</dt> 
 
<dt>```</dt> 
 
<dt>/absolute/path/to/file1.fasta</dt> 
 
<dt>/absolute/path/to/file2.fa.gz</dt> 
 
<dt>```</dt> 
 
<dt><b>--kmer-size</b> (<i>unsigned 8 bit integer</i>)</dt> 
<dd>The k-mer size influences the size estimates of the input. Choosing a k-mer size that is too small for your data will result in files appearing more similar than they really are. Likewise, a large k-mer size might miss out on certain similarities. For DNA sequences, a k-mer size between [16,32] has proven to work well. Default: 19.</dd> 
<dt><b>--num-hash-functions</b> (<i>unsigned 64 bit integer</i>)</dt> 
<dd>The number of hash functions to use when building the HIBF from the resulting layout. This parameter is needed to correctly estimate the index size when computing the layout. Default: 2.</dd> 
<dt><b>--false-positive-rate</b> (<i>double</i>)</dt> 
<dd>The false positive rate you aim for when building the HIBF from the resulting layout. This parameter is needed to correctly estimate the index size when computing the layout. Default: 0.05.</dd> 
<dt><b>--output-filename</b> (<i>std::filesystem::path</i>)</dt> 
<dd>A file name for the resulting layout. Default: &quot;binning.out&quot;.</dd> 
<dt><b>--threads</b> (<i>unsigned 64 bit integer</i>)</dt> 
<dd>The number of threads to use. Currently, only merging of sketches is parallelized, so if the flag --disable-rearrangement is set, --threads will have no effect. Default: 1. Value must be in range [1,18446744073709551615].</dd>
</dl> <h3>HyperLogLog Sketches:</h3>
<p>To improve the layout, you can estimate the sequence similarities using HyperLogLog sketches.</p>
<dl> 
<dt><b>--disable-estimate-union</b></dt> 
<dd>The sketches are used to estimate the sequence similarity among a set of user bins. This will improve the layout computation as merging user bins that do not increase technical bin sizes will be preferred. This may use more RAM and can be disabled in RAM-critical environments. Attention: Also disables rearrangement which depends on union estimations.</dd> 
<dt><b>--disable-rearrangement</b></dt> 
<dd>As a preprocessing step, rearranging the order of the given user bins based on their sequence similarity may lead to favourable small unions and thus a smaller index. Depending on the number of input samples (user bins), this may be time-consuming and can thus be disabled if a suboptimal layout is sufficient.</dd>
</dl> <h3>Parameter Tweaking:</h3> <h3>Special options</h3> <h2>REFERENCES</h2>
<p>[1] Philippe Flajolet, Éric Fusy, Olivier Gandouet, Frédéric Meunier. HyperLogLog: the analysis of a near-optimal cardinality estimation algorithm. AofA: Analysis of Algorithms, Jun 2007, Juan les Pins, France. pp.137-156. hal-00406166v2, https://doi.org/10.46298/dmtcs.3545</p> <h3>Common options</h3>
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
<p><b>Last update: </b>Unavailable <br/> <b>Raptor-layout version: </b>3.0.1 (commit unavailable) <br/> <b>Sharg version: </b>1.1.1 <br/> <b>SeqAn version: </b>3.4.0</p> <h2>URL</h2>
<p>https://github.com/seqan/raptor</p> <h2>LEGAL</h2>
<p><b>Raptor-layout Copyright: </b>BSD 3-Clause License <br/> <b>Author: </b>Svenja Mehringer <br/> <b>Contact: </b>svenja.mehringer@fu-berlin.de <br/> <b>SeqAn Copyright: </b>2006-2023 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite: </b>Raptor: A fast and space-efficient pre-filter for querying very large collections of nucleotide sequences; Enrico Seiler, Svenja Mehringer, Mitra Darvish, Etienne Turc, and Knut Reinert; iScience 2021 24 (7): 102782. doi: https://doi.org/10.1016/j.isci.2021.102782 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>
