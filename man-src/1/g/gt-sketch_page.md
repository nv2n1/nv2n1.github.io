---
title: "gt-sketch_page(1)"
name: "gt-sketch_page"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-sketch_page/"
description: "gt-sketch_page – Draw a multi-page PDF/PS representation of an annotation file."
---

<p>gt-sketch_page – Draw a multi-page PDF/PS representation of an annotation file.</p> <h2>SYNOPSIS</h2>
<pre><code>gt sketch_page outfile annotationfile</code></pre><h2>DESCRIPTION</h2>
<p><b>-seqid</b> [<i>string</i>]</p>
<p>sequence region to draw default: first in file</p>
<p><b>-text</b> [<i>string</i>]</p>
<p>text to show in header default: file name</p>
<p><b>-fontsize</b> [<i>value</i>]</p>
<p>header and footer font size (in points) (default: 10.000000)</p>
<p><b>-range</b> [<i>start</i> <i>end</i>]</p>
<p>range to draw (e.g. 100 10000) default: full range</p>
<p><b>-linewidth</b> [<i>value</i>]</p>
<p>base width of a single repeated unit (default: 2000)</p>
<p><b>-width</b> [<i>value</i>]</p>
<p>page width in millimeters (default: DIN A4) (default: 210.000000)</p>
<p><b>-height</b> [<i>value</i>]</p>
<p>page height in millimeters (default: DIN A4) (default: 297.000000)</p>
<p><b>-format</b> [<i>...</i>]</p>
<p>output format choose from: pdf|ps (default: pdf)</p>
<p><b>-style</b> [<i>string</i>]</p>
<p>style file to use default: gtdata/sketch/default.style</p>
<p><b>-seqfile</b> [<i>filename</i>]</p>
<p>sequence file for GC content view (default: undefined)</p>
<p><b>-help</b></p>
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
