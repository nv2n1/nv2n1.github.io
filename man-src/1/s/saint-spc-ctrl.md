---
title: "saint-spc-ctrl(1)"
name: "saint-spc-ctrl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saint-spc-ctrl/"
description: "saint-spc-ctrl – run SAINT with control data"
---

<p>saint-spc-ctrl – run SAINT with control data</p> <h2>SYNOPSIS</h2>
<pre><code>saint-spc-ctrl [interactionFile] [preyFile] [baitFile] [nburnin] [niter] [lowMode] [minFold] [normalize]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>nburnin = 2000: number of burn-in iterations in MCMC.</dd> 
 
<dd>niter = 10000: number of main iterations in MCMC.</dd> 
 
<dd>lowMode = 0/1 : exclude extremely high counts in the model.</dd> 
 
<dd>- If baits are densely connected or dataset is small (few baits), use 1.</dd> 
 
<dd>- otherwise, use 0.</dd> 
 
<dd>minFold = 0/1 : forcing separation between true and false distributions.</dd> 
 
<dd>- If user wishes to allow typical contaminants with significant</dd> 
 
<dd>differential enrichment over control purifications, use 0.</dd> 
 
<dd>- otherwise, use 1.</dd> 
 
<dd>normalize = 0/1 : divide the counts by the total spectral counts in each IP.</dd> 
 
<dd>nburnin = 2000: number of burn-in iterations in MCMC.</dd> 
 
<dd>niter = 10000: number of main iterations in MCMC.</dd> 
 
<dd>lowMode = 0/1 : exclude extremely high counts in the model.</dd> 
 
<dd>- If baits are densely connected or dataset is small (few baits), use 1.</dd> 
 
<dd>- otherwise, use 0.</dd> 
 
<dd>minFold = 0/1 : forcing separation between true and false distributions.</dd> 
 
<dd>- If user wishes to allow typical contaminants with significant</dd> 
 
<dd>differential enrichment over control purifications, use 0.</dd> 
 
<dd>- otherwise, use 1.</dd> 
 
<dd>normalize = 0/1 : divide the counts by the total spectral counts in each IP.</dd>
</dl> <h2>SEE ALSO</h2>
<p>You can download a PDF file with more detailed instructions from</p>
<dl> 
 
<dd>http://sourceforge.net/projects/saint-apms/files/</dd>
</dl>
<p>which is called saint-vignette-&lt;YYYYMonDD&gt;.pdf.</p>
