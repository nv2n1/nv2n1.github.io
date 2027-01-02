---
title: "bp_nexus2nh(1)"
name: "bp_nexus2nh"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_nexus2nh/"
description: "bp_nexus2nh – convert nexus format trees (from PAUP* and MrBayes) to new hampshire"
---

<p>bp_nexus2nh – convert nexus format trees (from PAUP* and MrBayes) to new hampshire</p> <h2>SYNOPSIS</h2>
<pre><code> bp_nexus2nh file.nexus &gt; file.nh
 # OR pipe in through STDIN
 cat file.nexus | bp_nexus2nh &gt; file.nh
 # OR specify an output
 bp_nexus2nh -o file.nh file.nexus</code></pre><h2>DESCRIPTION</h2>
<p>Convert Nexus Tree files into Newick/New Hampshire format tree files.</p>
