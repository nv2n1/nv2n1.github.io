---
title: "gt-tallymer-search(1)"
name: "gt-tallymer-search"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-tallymer-search/"
description: "gt-tallymer-search – Search a set of k-mers in an index constructed by ``gt tallymer mkindex''."
---

<p>gt-tallymer-search – Search a set of k-mers in an index constructed by ``gt tallymer mkindex''.</p> <h2>SYNOPSIS</h2>
<pre><code>gt tallymer search [options] -tyr tallymer-index -q queryfile0 [queryfile1..] [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>-tyr</b> [<i>string</i>]</p>
<p>specify tallymer-index (default: undefined)</p>
<p><b>-q</b></p>
<p>specify query file names</p>
<p><b>-strand</b> [<i>string</i>]</p>
<p>specify the strand to be searched: use f (for forward strand) or p (for reverse complemented strand) or fp (for both); default is f (default: f)</p>
<p><b>-output</b></p>
<p>specify output flags (qseqnum, qpos, counts, sequence)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;kurtz@zbh.uni-hamburg.de&gt;.</p>
