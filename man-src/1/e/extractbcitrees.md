---
title: "extractBCITrees(1)"
name: "extractbcitrees"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extractbcitrees/"
description: "extractBCITrees – part of mauveAligner package reads all trees and their posterior from a set of MrBayes .trprobs files"
---

<p>extractBCITrees – part of mauveAligner package reads all trees and their posterior from a set of MrBayes .trprobs files</p> <h2>SYNOPSIS</h2>
<pre><code>extractBCITrees &lt;random seed&gt; &lt;BCI threshold&gt; &lt;max output trees&gt; &lt;MrBayes .trprobs input file 1 .. N&gt; &lt;nexus output file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This program reads all trees and their posterior from a set of MrBayes .trprobs files and sums and normalizes posteriors for each topology. All trees that meet a Bayes Credible Interval threshold will be saved, up to some maximum number of trees. &lt;BCI Threshold&gt; A number between 0 and 1 giving the BCI threshold. 0.9 is a good choice. &lt;max output trees&gt; Limit the output to this many trees. All trees in the input file must have the same number of taxa and the same taxon labels</p>
