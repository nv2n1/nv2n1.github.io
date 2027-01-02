---
title: "gthconsensus(1)"
name: "gthconsensus"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gthconsensus/"
description: "gthconsensus – build consensus spliced alignments"
---

<p>gthconsensus – build consensus spliced alignments</p> <h2>SYNOPSIS</h2>
<pre><code>gthconsensus [option ...] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>Show GenomeThreader output files containing intermediate results and assemble the contained spliced alignments to consensus spliced alignments.</p> <h2>OPTIONS</h2>
<p><b>-translationtable</b></p>
<p>set the codon translation table used for codon translation in matching, DP, and output default: 1</p>
<p><b>-v</b></p>
<p>be verbose default: no</p>
<p><b>-xmlout</b></p>
<p>show output in XML format default: no</p>
<p><b>-gff3out</b></p>
<p>show output in GFF3 format default: no</p>
<p><b>-md5ids</b></p>
<p>show MD5 fingerprints as sequence IDs default: no</p>
<p><b>-o</b></p>
<p>redirect output to specified file default: undefined</p>
<p><b>-gzip</b></p>
<p>write gzip compressed output file default: no</p>
<p><b>-bzip2</b></p>
<p>write bzip2 compressed output file default: no</p>
<p><b>-force</b></p>
<p>force writing to output file default: no</p>
<p><b>-gs2out</b></p>
<p>output in old GeneSeqer2 format default: no</p>
<p><b>-minalignmentscore</b></p>
<p>set the minimum alignment score for spliced alignments to be included into the set of spliced alignments default: 0.00</p>
<p><b>-maxalignmentscore</b></p>
<p>set the maximum alignment score for spliced alignments to be included into the set of spliced alignments default: 1.00</p>
<p><b>-mincoverage</b></p>
<p>set the minimum coverage for spliced alignments to be included into the set of spliced alignments default: 0.00</p>
<p><b>-maxcoverage</b></p>
<p>set the maximum coverage for spliced alignments to be included into the set of spliced alignments default: 9999.99</p>
<p><b>-intermediate</b></p>
<p>stop after calculation of spliced alignments and output results in reusable XML format. Do not process this output yourself, use the ``normal'' XML output instead! default: no</p>
<p><b>-help</b></p>
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
