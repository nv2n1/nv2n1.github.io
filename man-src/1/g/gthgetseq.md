---
title: "gthgetseq(1)"
name: "gthgetseq"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gthgetseq/"
description: "gthgetseq – get FASTA sequences from GenomeThreader files"
---

<p>gthgetseq – get FASTA sequences from GenomeThreader files</p> <h2>SYNOPSIS</h2>
<pre><code>gthgetseq -getcdna | -getprotein | -getgenomic [option ...] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>Get FASTA sequences from GenomeThreader files containing intermediate results. The sequences are shown on stdout.</p> <h2>OPTIONS</h2>
<p><b>-getcdna</b></p>
<p>get cDNA/EST sequences default: no</p>
<p><b>-getcdnacomp</b></p>
<p>get complement of cDNA/EST sequences default: no</p>
<p><b>-getprotein</b></p>
<p>get protein sequences default: no</p>
<p><b>-getproteincomp</b></p>
<p>get complement of protein sequences default: no</p>
<p><b>-getgenomic</b></p>
<p>get genomic sequences default: no</p>
<p><b>-getgenomiccomp</b></p>
<p>get complement of genomic sequences default: no</p>
<p><b>-minalignmentscore</b></p>
<p>set the minimum alignment score for spliced alignments to be included into the set of spliced alignments default: 0.00</p>
<p><b>-maxalignmentscore</b></p>
<p>set the maximum alignment score for spliced alignments to be included into the set of spliced alignments default: 1.00</p>
<p><b>-mincoverage</b></p>
<p>set the minimum coverage for spliced alignments to be included into the set of spliced alignments default: 0.00</p>
<p><b>-maxcoverage</b></p>
<p>set the maximum coverage for spliced alignments to be included into the set of spliced alignments default: 9999.99</p>
<p><b>-gzip</b></p>
<p>gzip compressed input file(s) default: no</p>
<p><b>-bzip2</b></p>
<p>bzip2 compressed input file(s) default: no</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
