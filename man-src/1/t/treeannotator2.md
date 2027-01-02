---
title: "treeannotator2(1)"
name: "treeannotator2"
section: "1"
letter: "t"
url: "/docs/linux/man/1-treeannotator2/"
description: "treeannotator2 – MCMC Output analysis of beast2 package"
---

<p>treeannotator2 – MCMC Output analysis of beast2 package</p> <h2>SYNOPSIS</h2>
<pre><code>treeannotator [-heights &lt;keep|median|mean|ca&gt;] [-burnin &lt;i&gt;] [-b &lt;i&gt;] [-limit &lt;r&gt;] [-target &lt;target_file_name&gt;] [-help] [-forceDiscrete] [-lowMem] [-hpd2D &lt;r&gt;] &lt;input-file-name&gt; [&lt;output-file-name&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>BEAST is a cross-platform program for Bayesian MCMC analysis of molecular sequences. It is entirely orientated towards rooted, time-measured phylogenies inferred using strict or relaxed molecular clock models. It can be used as a method of reconstructing phylogenies but is also a framework for testing evolutionary hypotheses without conditioning on a single tree topology. BEAST uses MCMC to average over tree space, so that each tree is weighted proportional to its posterior probability. Included is a simple to use user-interface program for setting up standard analyses and a suit of programs for analysing the results.</p>
<p>This treeannotator version matches beast2-mcmc which is no new upstream version of beast-mcmc (1.x) but rather a rewritten version.</p> <h2>OPTIONS</h2>
<p><b>-heights</b> an option of 'keep' (default), 'median', 'mean' or 'ca'</p>
<p><b>-burnin</b> the percentage of states to be considered as 'burn-in'</p>
<p><b>-b</b> the percentage of states to be considered as 'burn-in'</p>
<p><b>-limit</b> the minimum posterior probability for a node to be annotated</p>
<p><b>-target</b> specifies a user target tree to be annotated</p>
<p><b>-help</b> option to print this message</p>
<p><b>-forceDiscrete</b> forces integer traits to be treated as discrete traits.</p>
<p><b>-lowMem</b> use less memory, which is a bit slower.</p>
<p><b>-hpd2D</b> the HPD interval to be used for the bivariate traits</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>treeannotator2 test.trees out.txt</dd> 
 
<dd>treeannotator2 <b>-burnin</b> 10 <b>-heights</b> mean test.trees out.txt</dd> 
 
<dd>treeannotator2 <b>-burnin</b> 20 <b>-target</b> map.tree test.trees out.txt</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
