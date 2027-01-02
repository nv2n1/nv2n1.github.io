---
title: "faidx(1)"
name: "faidx"
section: "1"
letter: "f"
url: "/docs/linux/man/1-faidx/"
description: "faidx – Fetch sequences from FASTA"
---

<p>faidx – Fetch sequences from FASTA</p> <h2>SYNOPSIS</h2>
<pre><code>faidx [-h] [-b BED] [-o OUT] [-i {bed,chromsizes,nucleotide,transposed}] [-c] [-r] [-n | -f] [-x] [-l] [-s DEFAULT_SEQ] [-d DELIMITER] [-g REGEX] [-m | -M] [--version] fasta [regions [regions ...]]</code></pre><h2>DESCRIPTION</h2>
<p>Fetch sequences from FASTA. If no regions are specified, all entries in the input file are returned. Input FASTA file must be consistently line-wrapped, and line wrapping of output is based on input line lengths.</p> <h2>OPTIONS</h2> <h3>Positional arguments</h3>
<dl> 
<dt>fasta</dt> 
<dd>FASTA file</dd> 
<dt>regions</dt> 
<dd>space separated regions of sequence to fetch e.g. chr1:1-1000</dd>
</dl> <h3>Optional arguments</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-b</b> BED, <b>--bed</b> BED</dt> 
<dd>bed file of regions</dd> 
<dt><b>-o</b> OUT, <b>--out</b> OUT</dt> 
<dd>output file name (default: stdout)</dd> 
<dt><b>-i</b> {bed,chromsizes,nucleotide,transposed}, <b>--transform</b> {bed,chromsizes,nucleotide,transposed}</dt> 
<dd>transform the requested regions into another format. default: None</dd> 
<dt><b>-c</b>, <b>--complement</b></dt> 
<dd>complement the sequence. default: False</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>reverse the sequence. default: False</dd> 
<dt><b>-n</b>, <b>--no-names</b></dt> 
<dd>omit sequence names from output. default: False</dd> 
<dt><b>-f</b>, <b>--full-names</b></dt> 
<dd>output full names including description. default: False</dd> 
<dt><b>-x</b>, <b>--split-files</b></dt> 
<dd>write each region to a separate file (names are derived from regions)</dd> 
<dt><b>-l</b>, <b>--lazy</b></dt> 
<dd>fill in <b>--default-seq</b> for missing ranges. default: False</dd> 
<dt><b>-s</b> DEFAULT_SEQ, <b>--default-seq</b> DEFAULT_SEQ</dt> 
<dd>default base for missing positions and masking. default: N</dd> 
<dt><b>-d</b> DELIMITER, <b>--delimiter</b> DELIMITER</dt> 
<dd>delimiter for splitting names to multiple values (duplicate names will be discarded). default: None</dd> 
<dt><b>-g</b> REGEX, <b>--regex</b> REGEX</dt> 
<dd>regular expression for filtering non-matching sequence names. default: .*</dd> 
<dt><b>-m</b>, <b>--mask-with-default-seq</b></dt> 
<dd>mask the FASTA file using <b>--default-seq</b> default: False</dd> 
<dt><b>-M</b>, <b>--mask-by-case</b></dt> 
<dd>mask the FASTA file by changing to lowercase. default: False</dd> 
<dt><b>--version</b></dt> 
<dd>print pyfaidx version number</dd>
</dl> <h2>SEE ALSO</h2>
<p>Please cite: Shirley MD, Ma Z, Pedersen BS, Wheelan SJ. (2015) Efficient &quot;pythonic&quot; access to FASTA files using pyfaidx. PeerJ PrePrints 3:e1196 https://dx.doi.org/10.7287/peerj.preprints.970v1</p>
