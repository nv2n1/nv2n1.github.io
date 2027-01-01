---
title: "gt-featureindex(1)"
name: "gt-featureindex"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-featureindex/"
description: "gt-featureindex – Retrieve annotations from a persistent feature index as GFF3 output."
---

<p>gt-featureindex – Retrieve annotations from a persistent feature index as GFF3 output.</p> <h2>SYNOPSIS</h2>
<pre><code>gt featureindex [option ...] indexfilename</code></pre><h2>DESCRIPTION</h2>
<p><b>-range</b> [<i>start</i> <i>end</i>]</p>
<p>range constraint for index query (default: undefined)</p>
<p><b>-seqid</b> [<i>string</i>]</p>
<p>sequence region (default: undefined)</p>
<p><b>-retain</b> [<i>yes|no</i>]</p>
<p>retain attributes (default: yes)</p>
<p><b>-backend</b> [<i>...</i>]</p>
<p>database backend to use choose from [sqlite] (default: sqlite)</p>
<p><b>-filename</b> [<i>string</i>]</p>
<p>filename for feature database (sqlite backend only) (default: undefined)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
