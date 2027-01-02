---
title: "ncbi-acc-download(1)"
name: "ncbi-acc-download"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncbi-acc-download/"
description: "ncbi-acc-download – download genome files from NCBI by accession"
---

<p>ncbi-acc-download – download genome files from NCBI by accession</p> <h2>SYNOPSIS</h2>
<pre><code>ncbi-acc-download [-h] [-m {nucleotide,protein}] [-e {none,loads,all}]</code></pre><h2>DESCRIPTION</h2>
<p>Script to download sequences from GenBank/RefSeq by accession through the NCBI ENTREZ API.</p> <h2>OPTIONS</h2>
<p>[-F {fasta,genbank,featuretable,gff3}] [-o OUT] [-p PREFIX] [-r] [--url] [-v] NCBI-accession [NCBI-accession ...]</p> <h3>positional arguments:</h3>
<dl> 
 
<dd>NCBI-accession</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-m</b> {nucleotide,protein}, <b>--molecule</b> {nucleotide,protein}</dt> 
<dd>Molecule type to download. Default: nucleotide</dd> 
<dt><b>-e</b> {none,loads,all}, <b>--extended-validation</b> {none,loads,all}</dt> 
<dd>Perform extended validation. Possible options are 'none' to skip validation, 'loads' to check if the sequence file loads in Biopython, or 'all' to run all checks. Default: none</dd> 
<dt><b>-F</b> {fasta,genbank,featuretable,gff3}, <b>--format</b> {fasta,genbank,featuretable,gff3}</dt> 
<dd>File format to download nucleotide sequences in. Default: genbank</dd> 
<dt><b>-o</b> OUT, <b>--out</b> OUT</dt> 
<dd>Single filename to use for the combined output.</dd> 
<dt><b>-p</b> PREFIX, <b>--prefix</b> PREFIX</dt> 
<dd>Filename prefix to use for output files instead of using the NCBI ID.</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>Recursively get all entries of a WGS entry.</dd> 
<dt><b>--url</b></dt> 
<dd>Instead of downloading the sequences, just print the URLs to stdout.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print a progress indicator.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
