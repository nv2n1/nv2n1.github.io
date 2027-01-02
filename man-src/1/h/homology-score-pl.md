---
title: "homology-score.pl(1)"
name: "homology-score-pl"
section: "1"
letter: "h"
url: "/docs/linux/man/1-homology-score-pl/"
description: "homology-score.pl – generates homology scorse from murasaki anchor files"
---

<p>homology-score.pl – generates homology scorse from murasaki anchor files</p> <h2>SYNOPSIS</h2>
<pre><code>filter.pl [options] &lt;murasaki ailgnment file&gt; [output file]</code></pre><h2>OPTIONS</h2>
<pre> --aligner=&lt;alignment program&gt; =&gt; Selects the aligner program.
     Options are clustalw (slow but won't die on large anchors),
     or muscle (fast, but dies on anchors longer than 20k).
     Default is Muscle.
</pre>
