---
title: "reapr-stats(1)"
name: "reapr-stats"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reapr-stats/"
description: "reapr-stats – generate REAPR stats from a BAM file"
---

<p>reapr-stats – generate REAPR stats from a BAM file</p> <h2>SYNOPSIS</h2>
<pre><code>reapr stats [options] &lt;preprocess-output-directory&gt; &lt;outprefix&gt;</code></pre><h2>OPTIONS</h2>
<p><b>-f</b> &lt;int&gt;</p>
<p>Insert size [ave from stats.txt]</p>
<p><b>-i</b> &lt;int&gt;</p>
<p>Minimum insert size [pc1 from stats.txt]</p>
<p><b>-j</b> &lt;int&gt;</p>
<p>Maximum insert size [pc99 from stats.txt]</p>
<p><b>-m</b> &lt;int&gt;</p>
<p>Maximum read length (this doesn’t need to be exact, it just determines memory allocation, so must be &gt;= max read length) [2000]</p>
<p><b>-p</b> &lt;string&gt;</p>
<p>Name of .gz perfect mapping file made by <b>perfectmap</b></p>
<p><b>-q</b> &lt;int&gt;</p>
<p>Ignore reads with mapping quality less than this [0]</p>
<p><b>-s</b> &lt;int&gt;</p>
<p>Calculate FCD error every n-th base [ceil((fragment size) / 1000)]</p>
<p><b>-u</b> &lt;string&gt;</p>
<p>File containing list of chromosomes to look at (one per line)</p> <h2>SEE ALSO</h2>
<p>reapr(1)</p>
