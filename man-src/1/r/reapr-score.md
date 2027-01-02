---
title: "reapr-score(1)"
name: "reapr-score"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reapr-score/"
description: "reapr-score – calculate scores and assembly errors"
---

<p>reapr-score – calculate scores and assembly errors</p> <h2>SYNOPSIS</h2>
<pre><code>reapr score [options] &lt;assembly.fa.gaps.gz&gt; &lt;in.bam&gt; &lt;statsprefix&gt; &lt;FCDcutoff&gt; &lt;outprefix&gt;</code></pre><h2>OPTIONS</h2>
<p><b>-f</b> &lt;int&gt;</p>
<p>Minimum inner fragment coverage [1]</p>
<p><b>-g</b> &lt;int&gt;</p>
<p>Max gap length to call over [0.5 * outer_mean_insert_size]</p>
<p><b>-l</b> &lt;int&gt;</p>
<p>Length of window [100]</p>
<p><b>-p</b> &lt;int&gt;</p>
<p>Use perfect mapping reads score with given min coverage. Incompatible with -P.</p>
<p><b>-P</b> &lt;int&gt;</p>
<p>Same as -p, but force the score to be zero at any position with at least the given coverage of perfect mapping reads and which has an OK insert plot, , i.e. perfect mapping reads + insert distribution override all other tests when calculating the score. Incompatible with -p.</p>
<p><b>-q</b> &lt;float&gt;</p>
<p>Max bad read ratio [0.33]</p>
<p><b>-r</b> &lt;int&gt;</p>
<p>Min read coverage [max(1, mean_read_cov - 4 * read_cov_stddev)]</p>
<p><b>-R</b> &lt;int&gt;</p>
<p>Repeat calling cutoff. -R N means call a repeat if fragment coverage is &gt;= N times (expected coverage). Use -R 0 to not call repeats [2]</p>
<p><b>-s</b> &lt;int&gt;</p>
<p>Min score to report in errors file [0.4]</p>
<p><b>-u</b> &lt;int&gt;</p>
<p>FCD error window length for error calling [insert_size / 2]</p>
<p><b>-w</b> &lt;float&gt;</p>
<p>Min percentage of bases in window needed to call as bad [0.8]</p> <h2>SEE ALSO</h2>
<p>reapr(1)</p>
