---
title: "gt-sketch(1)"
name: "gt-sketch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-sketch/"
description: "gt-sketch – Create graphical representation of GFF3 annotation files."
---

<p>gt-sketch – Create graphical representation of GFF3 annotation files.</p> <h2>SYNOPSIS</h2>
<pre><code>gt sketch [option ...] image_file [GFF3_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-pipe</b> [<i>yes|no</i>]</p>
<p>use pipe mode (i.e., show all gff3 features on stdout) (default: no)</p>
<p><b>-flattenfiles</b> [<i>yes|no</i>]</p>
<p>do not group tracks by source file name and remove file names from track description (default: no)</p>
<p><b>-seqid</b> [<i>string</i>]</p>
<p>sequence region identifier default: first one in file</p>
<p><b>-start</b> [<i>value</i>]</p>
<p>start position default: first region start</p>
<p><b>-end</b> [<i>value</i>]</p>
<p>end position default: last region end</p>
<p><b>-width</b> [<i>value</i>]</p>
<p>target image width (in pixel) (default: 800)</p>
<p><b>-style</b> [<i>string</i>]</p>
<p>style file to use (default: undefined)</p>
<p><b>-format</b> [<i>...</i>]</p>
<p>output graphics format choose from png|pdf|svg|ps (default: png)</p>
<p><b>-input</b> [<i>...</i>]</p>
<p>input data format choose from gff|bed|gtf (default: gff)</p>
<p><b>-addintrons</b> [<i>yes|no</i>]</p>
<p>add intron features between existing exon features (before drawing) (default: no)</p>
<p><b>-unsafe</b> [<i>yes|no</i>]</p>
<p>enable unsafe mode for style file (default: no)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
