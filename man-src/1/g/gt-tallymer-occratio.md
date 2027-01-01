---
title: "gt-tallymer-occratio(1)"
name: "gt-tallymer-occratio"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-tallymer-occratio/"
description: "gt-tallymer-occratio – Compute occurrence ratio for a set of sequences represented by an enhanced suffix array."
---

<p>gt-tallymer-occratio – Compute occurrence ratio for a set of sequences represented by an enhanced suffix array.</p> <h2>SYNOPSIS</h2>
<pre><code>gt tallymer occratio [options] -esa suffixerator-index [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>-esa</b> [<i>string</i>]</p>
<p>specify suffixerator-index (mandatory option) (default: undefined)</p>
<p><b>-minmersize</b> [<i>value</i>]</p>
<p>specify minimum mer size for which to compute the occurrence distribution (default: 0)</p>
<p><b>-maxmersize</b> [<i>value</i>]</p>
<p>specify maximum mer size for which to compute the occurrence distribution (default: 0)</p>
<p><b>-step</b> [<i>value</i>]</p>
<p>specify step size when specifying mer sizes (default: 1)</p>
<p><b>-mersizes</b></p>
<p>specify mer sizes as non-empty sequence of non decreasing positive integers</p>
<p><b>-output</b></p>
<p>use combination of the following keywords: unique nonunique nonuniquemulti relative total to specify kind of output</p>
<p><b>-scan</b> [<i>yes|no</i>]</p>
<p>read suffixerator-index sequentially instead of mapping it to memory (default: no)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;kurtz@zbh.uni-hamburg.de&gt;.</p>
