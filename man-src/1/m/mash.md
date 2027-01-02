---
title: "mash(1)"
name: "mash"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mash/"
description: "mash – fast genome and metagenome distance estimation using MinHash"
---

<p>mash – fast genome and metagenome distance estimation using MinHash</p> <h2>SYNOPSIS</h2>
<pre><code>mash &lt;command&gt; [options] [arguments ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mash</b> is the main executable for the <b>Mash</b> software. The actual functionality is provided by the subtools ('commands'):</p> <h3>Commands</h3>
<p><b>bounds</b></p>
<p>Print a table of Mash error bounds.</p>
<p><b>dist</b></p>
<p>Estimate the distance of query sequences to references.</p>
<p><b>info</b></p>
<p>Display information about sketch files.</p>
<p><b>paste</b></p>
<p>Create a single sketch file from multiple sketch files.</p>
<p><b>screen</b></p>
<p>Determine whether query sequences are within a larger pool of sequences.</p>
<p><b>sketch</b></p>
<p>Create sketches (reduced representations for fast operations).</p>
<p><b>triangle</b></p>
<p>Estimate a lower-triangular distance matrix.</p> <h2>SEE ALSO</h2>
<p>mash-dist(1), mash-info(1), mash-paste(1), mash-screen(1), mash-sketch(1), mash-triangle(1)</p>
