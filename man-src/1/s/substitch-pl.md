---
title: "substitch.pl(1)"
name: "substitch-pl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-substitch-pl/"
description: "substitch.pl – Split/merge stitch files into/out of stitch files"
---

<p>substitch.pl -- Split/merge stitch files into/out of stitch files</p> <h2>SYNOPSIS</h2>
<p>substitch.pl --split 5 allchromosomes.stitch #split big stitch into 5 roughly equal chunks</p><pre><code>substitch.pl --project allspecies.seqs sub.anchors #project some anchors into a different coordinate space (as long as the stitch component sequences match)</code></pre><h2>OPTIONS</h2>
<p>--verbose =&gt; makes more verbose --faketfidf =&gt; fake tfidf scores based on score stat in file</p>
<p>Note on split: This program does not claim to produce an optimal splitting. It tries a couple heuristics, refines the results, and picks the best arrangement it's found so far. Technically this is a variation on the traditional &quot;trunk packing problem,&quot; which is (at least in the abstract case) NP-hard, if I remember 15-251 correctly. This particular variety of trunk packing however, seems like it should be solvable faster (worst case some n^k dynamic programming I think, but I'm betting this way is faster and tons easier to write for 90% of the cases out there). If anyone reading this goes &quot;You moron, this has been solved a thousand times already,&quot; please let me know how: krisp@dna.bio.keio.ac.jp</p>
