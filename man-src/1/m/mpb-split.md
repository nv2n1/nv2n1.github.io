---
title: "mpb-split(1)"
name: "mpb-split"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpb-split/"
description: "mpb-split – compute eigenmodes with MPB using multiple processes"
---

<p>mpb-split – compute eigenmodes with MPB using multiple processes</p> <h2>SYNOPSIS</h2>
<pre><code>mpb-split NUM-SPLIT [DEFINITION]... [CTLFILE]...</code></pre><h2>DESCRIPTION</h2>
<p>mpb-split is a parallelizing front-end to MIT Photonic Bands (MPB). For a computation with several k points, it splits the list of k points over multiple processes. Of course, this will only benefit you on a system where different processes will run on different processors, such as an SMP or a cluster with automatic process migration (e.g. MOSIX). mpb-split is actually a trivial shell script, though, so you can easily modify it if you need to use a special command to launch processes on other processors/machines.</p>
<p>MIT Photonic Bands (MPB) is a free program to compute the band structures (dispersion relations) and electromagnetic modes of periodic dielectric structures, and is applicable both to photonic crystals (photonic band-gap materials) and a wide range of other optical problems.</p>
<p>More information on MPB, including a detailed manual, can be found online at the MPB home page: <i>http://ab-initio.mit.edu/mpb/</i></p>
<p>A typical invocation of <i>mpb-split</i> looks like:</p>
<p> mpb-split num-split foo.ctl &gt;&amp; foo.out</p>
<p>This causes <i>mpb-split</i> to process the control file foo.ctl, divide the k points into <b>num-split</b> equal chunks, run each list in a separate process with MPB, and redirect the output (in order) to foo.out. (One typically redirects output to a file, as the output is verbose and contains a number of comma-delimited datasets that one can extract by grepping.)</p>
<p>Overall, the behavior and arguments are the same as for <i>mpb</i> except that the first argument must be the integer <b>num-split</b>.</p>
<p>What <i>mpb-split</i> technically does is to set the MPB variable k-split-num to <b>num-split</b> and k-split-index to the index (starting with 0) of the chunk for each process. If you want, you can use these variables to divide the problem in some other way and then reset them to 1 and 0, respectively.</p> <h2>BUGS</h2>
<p>Send bug reports to S. G. Johnson, stevenj@alum.mit.edu.</p> <h2>AUTHORS</h2>
<p>Written by Steven G. Johnson. Copyright (c) 1999-2012 by the Massachusetts Institute of Technology.</p> <h2>SEE ALSO</h2>
<p>mpb(1), mpb-data(1)</p>
