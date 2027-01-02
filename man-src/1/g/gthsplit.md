---
title: "gthsplit(1)"
name: "gthsplit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gthsplit/"
description: "gthsplit – split GenomeThreader output files"
---

<p>gthsplit – split GenomeThreader output files</p> <h2>SYNOPSIS</h2>
<pre><code>gthsplit -alignmentscore | -coverage [option ...] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>Split GenomeThreader output files containing intermediate results.</p> <h2>OPTIONS</h2>
<p><b>-alignmentscore</b></p>
<p>split according to the overall alignment score (scr) default: no</p>
<p><b>-coverage</b></p>
<p>split according to coverage (cov) default: no</p>
<p><b>-range</b></p>
<p>set the percentage range used to create the sets default: 5</p>
<p><b>-minalignmentscore</b></p>
<p>set the minimum alignment score for spliced alignments to be included into the set of spliced alignments default: 0.00</p>
<p><b>-maxalignmentscore</b></p>
<p>set the maximum alignment score for spliced alignments to be included into the set of spliced alignments default: 1.00</p>
<p><b>-mincoverage</b></p>
<p>set the minimum coverage for spliced alignments to be included into the set of spliced alignments default: 0.00</p>
<p><b>-maxcoverage</b></p>
<p>set the maximum coverage for spliced alignments to be included into the set of spliced alignments default: 9999.99</p>
<p><b>-v</b></p>
<p>be verbose default: no</p>
<p><b>-gzip</b></p>
<p>write gzip compressed output file(s) default: no</p>
<p><b>-bzip2</b></p>
<p>write bzip2 compressed output file(s) default: no</p>
<p><b>-force</b></p>
<p>force writing to split files default: no</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
