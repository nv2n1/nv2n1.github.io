---
title: "saint-spc-noctrl(1)"
name: "saint-spc-noctrl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saint-spc-noctrl/"
description: "saint-spc-noctrl – run SAINT scoring algorithm for protein-protein interaction data using label free quantitative proteomics data"
---

<p>saint-spc-noctrl – run SAINT scoring algorithm for protein-protein interaction data using label free quantitative proteomics data</p> <h2>SYNOPSIS</h2>
<pre><code>saint-spc-noctrl [interactionFile] [preyFile] [baitFile] [nburnin] [niter] [fthres] [fgroup] [var] [normalize]</code></pre><h2>DESCRIPTION</h2>
<p><b>-burnin</b> and iter: burn-in period and main iteration of MCMC</p>
<p><b>-fthres</b>: frequency threshold above which probability is set to 0</p>
<p><b>-fgroup</b>: frequency boundary dividing high and low frequency groups</p>
<p><b>-var</b>: binary [0/1] indicator for modeling variance of the count data distributions</p>
<p><b>-normalize</b>: whether to normalize the counts by total spectral counts</p> <h2>SEE ALSO</h2>
<p>You can download a PDF file with more detailed instructions from</p>
<dl> 
 
<dd>http://sourceforge.net/projects/saint-apms/files/</dd>
</dl>
<p>which is called saint-vignette-&lt;YYYYMonDD&gt;.pdf.</p>
