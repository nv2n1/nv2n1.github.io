---
title: "primeGEM(1)"
name: "primegem"
section: "1"
letter: "p"
url: "/docs/linux/man/1-primegem/"
description: "primeGEM – Guest-in-host tree reconciliation tool"
---

<p>primeGEM – Guest-in-host tree reconciliation tool</p> <h2>SYNOPSIS</h2>
<pre><code>primeGEM [OPTIONS] guest-tree species-tree [gene-species-map]</code></pre><h2>DESCRIPTION</h2>
<p><i>guest-tree</i> Name of file containing guest tree.</p>
<p><i>species-tree</i> Species tree in Newick format. with divergence times.</p>
<p><i>gene-species-map</i> A file that contains lines with a gene name in the first column and species name as found in the species tree in the second. You can also choose to associate the genes with species in the gene tree.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>-u</b></dt> 
<dd>Display help (this text).</dd> 
<dt><b>-o</b> <b><i>FILE</i></b></dt> 
<dd>Output filename.</dd> 
<dt><b>-i</b> <b><i>INT</i></b></dt> 
<dd>Number of iterations.</dd> 
<dt><b>-t</b> <b><i>INT</i></b></dt> 
<dd>Thinning</dd> 
<dt><b>-m</b></dt> 
<dd>Do maximum likelihood. No MCMC.</dd> 
<dt><b>-w</b> <b><i>INT</i></b></dt> 
<dd>Write to stderr INT times less often than to stdout.</dd> 
<dt><b>-s</b> <b><i>INT</i></b></dt> 
<dd>Seed for pseudo-random number generator. If set to 0 (default), the process id is used as seed.</dd> 
<dt><b>-q</b></dt> 
<dd>Do not output diagnostics to stderr.</dd> 
<dt><b>-g</b></dt> 
<dd>Debug info.</dd> 
<dt><b>-l</b></dt> 
<dd>Output likelihood. No MCMC.</dd> 
<dt><b>-Gr</b></dt> 
<dd>reroot gene tree. Default is a fixed root.</dd> 
<dt><b>-Go</b></dt> 
<dd>Estimate orthology. Default is discard orthology data.</dd> 
<dt><b>-Gs</b></dt> 
<dd>record speciation probabilities (orthology probabilities will not be recorded)</dd> 
<dt><b>-Bf</b> <b><i>FLOAT</i></b> <b><i>FLOAT</i></b></dt> 
<dd>Fix the birth/death rates to these values</dd> 
<dt><b>-Bp</b> <b><i>FLOAT</i></b> <b><i>FLOAT</i></b></dt> 
<dd>start values of birth/death rate parameters</dd> 
<dt><b>-Bt</b> <b><i>FLOAT</i></b></dt> 
<dd>fix 'top time', the time between the first duplication and root of S, to this value.</dd> 
<dt><b>-Bb</b> <b><i>FLOAT</i></b></dt> 
<dd>The beta parameter for a prior distribution on species root distance.  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Some error occurred  </dd>
</dl> <h2>URL</h2>
<dl> 
<dt>The prime-phylo home page: http://prime.sbc.su.se</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>primeDTLSR</b>(1), <b>primeDLRS</b>(1), <b>showtree</b>(1), <b><a href="/docs/linux/man/1-chainsaw/">chainsaw</a></b>(1), <b>reconcile</b>(1), <b>reroot</b>(1), <b>tree2leafnames</b>(1), <b>treesize</b>(1)</p>
