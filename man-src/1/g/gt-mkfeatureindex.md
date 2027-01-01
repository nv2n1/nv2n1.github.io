---
title: "gt-mkfeatureindex(1)"
name: "gt-mkfeatureindex"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-mkfeatureindex/"
description: "gt-mkfeatureindex – Creates a new FeatureIndex from annotation data."
---

<p>gt-mkfeatureindex – Creates a new FeatureIndex from annotation data.</p> <h2>SYNOPSIS</h2>
<pre><code>gt mkfeatureindex [option ...] &lt;input filename(s)&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-backend</b> [<i>...</i>]</p>
<p>database backend to use choose from [sqlite] (default: sqlite)</p>
<p><b>-input</b> [<i>...</i>]</p>
<p>input data format choose from gff|bed|gtf (default: gff)</p>
<p><b>-filename</b> [<i>string</i>]</p>
<p>filename for feature database (sqlite backend only) (default: undefined)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
