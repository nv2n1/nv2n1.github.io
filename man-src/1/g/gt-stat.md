---
title: "gt-stat(1)"
name: "gt-stat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-stat/"
description: "gt-stat – Show statistics about features contained in GFF3 files."
---

<p>gt-stat – Show statistics about features contained in GFF3 files.</p> <h2>SYNOPSIS</h2>
<pre><code>gt stat [option ...] [GFF3_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-genelengthdistri</b> [<i>yes|no</i>]</p>
<p>show gene length distribution (default: no)</p>
<p><b>-genescoredistri</b> [<i>yes|no</i>]</p>
<p>show gene score distribution (default: no)</p>
<p><b>-exonlengthdistri</b> [<i>yes|no</i>]</p>
<p>show exon length distribution (default: no)</p>
<p><b>-exonnumberdistri</b> [<i>yes|no</i>]</p>
<p>show exon number distribution (default: no)</p>
<p><b>-intronlengthdistri</b> [<i>yes|no</i>]</p>
<p>show intron length distribution (default: no)</p>
<p><b>-cdslengthdistri</b> [<i>yes|no</i>]</p>
<p>show CDS length distribution (measured in amino acids) (default: no)</p>
<p><b>-source</b> [<i>yes|no</i>]</p>
<p>show the set of used source tags (column 2 in regular GFF3 lines) (default: no)</p>
<p><b>-addintrons</b> [<i>yes|no</i>]</p>
<p>add intron features between existing exon features (before computing stats) (default: no)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-o</b> [<i>filename</i>]</p>
<p>redirect output to specified file (default: undefined)</p>
<p><b>-gzip</b> [<i>yes|no</i>]</p>
<p>write gzip compressed output file (default: no)</p>
<p><b>-bzip2</b> [<i>yes|no</i>]</p>
<p>write bzip2 compressed output file (default: no)</p>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
