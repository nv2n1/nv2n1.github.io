---
title: "gt-tallymer-mkindex(1)"
name: "gt-tallymer-mkindex"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-tallymer-mkindex/"
description: "gt-tallymer-mkindex – Count and index k-mers in the given enhanced suffix array for a fixed value of k."
---

<p>gt-tallymer-mkindex – Count and index k-mers in the given enhanced suffix array for a fixed value of k.</p> <h2>SYNOPSIS</h2>
<pre><code>gt tallymer mkindex [options] -esa suffixerator-index [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>-esa</b> [<i>string</i>]</p>
<p>specify suffixerator-index (mandatory option) (default: undefined)</p>
<p><b>-mersize</b> [<i>value</i>]</p>
<p>Specify the mer size. (default: 20)</p>
<p><b>-minocc</b> [<i>value</i>]</p>
<p>Specify the minimum occurrence number for the mers to output/index (default: 0)</p>
<p><b>-maxocc</b> [<i>value</i>]</p>
<p>Specify the maximum occurrence number for the mers to output/index (default: 0)</p>
<p><b>-pl</b> [<i>value</i>]</p>
<p>specify prefix length for bucket boundary construction recommendation: use without argument; then a reasonable prefix length is automatically determined (default: 0)</p>
<p><b>-indexname</b> [<i>string</i>]</p>
<p>store the mers specified by options -maxocc and -minocc in an index (default: undefined)</p>
<p><b>-counts</b> [<i>yes|no</i>]</p>
<p>store counts of the mers (default: no)</p>
<p><b>-scan</b> [<i>yes|no</i>]</p>
<p>read enhanced suffix array sequentially instead of mapping it to memory (default: no)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;kurtz@zbh.uni-hamburg.de&gt;.</p>
