---
title: "primeDTLSR(1)"
name: "primedtlsr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-primedtlsr/"
description: "primeDTLSR – Guest-in-host tree inference tool"
---

<p>primeDTLSR – Guest-in-host tree inference tool</p> <h2>SYNOPSIS</h2>
<pre><code>primeDTLSR [OPTIONS] seqfile hostfile [gsfile]</code></pre><h2>DESCRIPTION</h2>
<p>Guest-in-host tree inference enabling reconciliation analysis using the underlying DTLRS model. Model properties:</p>

<dl> 
<dt>1)</dt> 
<dd>The guest tree topology evolves inside the host tree by means of duplication, loss and horizontal transfer events guided by homogeneous rates, much like a birth-death process. Lineages branch deterministically at host tree nodes.</dd> 
<dt>2)</dt> 
<dd>Relaxed molecular clock; sequence evolution rate variation over guest tree edges. Rates are drawn iid from specified distribution. Also, rate variation over sites may be added, using discretized gamma distribution with mean 1.</dd> 
<dt>3)</dt> 
<dd>Substitution model of choice; standard or user-defined. The implementation uses a discretization of the host tree to approximate the probability of all possible reconciliation realizations for the current parameter state.</dd>
</dl>
<p>The implementation uses a discretization of the host tree to approximate the probability of all possible reconciliation realizations for the current parameter state.</p>
<p><i>seqfile</i> is a file with aligned sequences for guest tree leaves.</p>
<p><i>hostfile</i> is a PrIME Newick file with host tree incl. divergence times. Leaves must have time 0 and root have time &gt; 0.</p>
<p><i>gsfile</i> is a tab-delimited file relating guest tree leaves to host tree leaves if info not included in <i>hostfile.</i></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>-u</b>, <b>-?</b></dt> 
<dd>Display help (this text).</dd> 
<dt><b>-o</b> <b><i>FILE</i></b></dt> 
<dd>Output filename. Defaults to stderr.</dd> 
<dt><b>-s</b> <b><i>UNSIGNED_INT</i></b></dt> 
<dd>Seed for pseudo-random number generator. Defaults to random seed.</dd> 
<dt><b>-i</b> <b><i>UNSIGNED_INT</i></b></dt> 
<dd>Number of iterations. Defaults to .</dd> 
<dt><b>-t</b> <b><i>UNSIGNED_INT</i></b></dt> 
<dd>Thinning, i.e. sample every &lt;value&gt;-th iteration. Defaults to .</dd> 
<dt><b>-w</b> <b><i>UNSIGNED_INT</i></b></dt> 
<dd>Output diagnostics to stderr every &lt;value&gt;-th sample. Defaults to .</dd> 
<dt><b>-q</b></dt> 
<dd>Do not output diagnostics. Non-quiet by default.</dd> 
<dt><b>-m</b> <b>MCMC|PDHC|PD</b></dt> 
<dd>Execution type (MCMC, posterior density hill-climbing from initial values, or just initial posterior density). Defaults to .</dd> 
<dt><b>-Sm</b> <b>UniformAA|JC69|JTT|UniformCodon|ArveCodon</b></dt> 
<dd>Substitution model. by default.</dd> 
<dt><b>-Su</b> <b>DNA|AminoAcid|Codon</b> &lt;Pi=float1 float2 ... floatn&gt; &lt;R=float1 float2 ...float(n*(n-1)/2)&gt;</dt> 
<dd>User-defined substitution model. The size of Pi and R must fit data type (DNA: n=4, AminoAcid: n=20, Codon: n=62). R is given as a flattened upper triangular matrix. Don't use both option -Su and -Sm.</dd> 
<dt><b>-Sn</b> <b><i>UNSIGNED_INT</i></b></dt> 
<dd>Number of steps of discretized Gamma-distribution for sequence evolution rate variation over sites. Defaults to (no variation).</dd> 
<dt><b>-Ed</b> <b>Gamma|InvG|LogN|Uniform</b></dt> 
<dd>Distribution for IID rate variation among edges. Defaults to .</dd> 
<dt><b>-Ep</b> <b><i>FLOAT</i></b> <b><i>FLOAT</i></b></dt> 
<dd>Initial mean and variance of edge rate distribution. Defaults to and .</dd> 
<dt><b>-Ef</b></dt> 
<dd>Fix mean and variance of edge rate distribution. Non-fixed by default.</dd> 
<dt><b>-Gi</b> <b><i>FILE</i></b></dt> 
<dd>Filename with initial guest tree topology.</dd> 
<dt><b>-Gg</b></dt> 
<dd>Fix initial guest tree topology, i.e. perform no branch-swapping. Non-fixed by default.</dd> 
<dt><b>-Bp</b> <b><i>FLOAT</i></b> <b><i>FLOAT</i></b> <b><i>FLOAT</i></b></dt> 
<dd>Initial duplication, loss and transfer rates. Defaults to , and .</dd> 
<dt><b>-Bf</b></dt> 
<dd>Fix duplication, loss and transfer rates to initial values. Non-fixed by default.</dd> 
<dt><b>-Bt</b> <b><i>FLOAT</i></b></dt> 
<dd>Override time span of edge above root in host tree. Must be greater than 0. Defaults to file-contained value.</dd> 
<dt><b>-Dt</b> <b><i>FLOAT</i></b></dt> 
<dd>Approximate discretization timestep. Set to 0 to divide edge generations into the same amount of parts (see -Di). Defaults to .</dd> 
<dt><b>-Di</b> <b><i>UNSIGNED_INT</i></b></dt> 
<dd>Minimum number of discretization subintervals per edge generation. If -Dt is set 0, this becomes the exact number of subintervals. Minimum 2. @Defaults to conf_value_from_cmake_DiscMinIvs@.</dd> 
<dt><b>-C</b> <b><i>UNSIGNED_INT</i></b></dt> 
<dd>Number of transfer counts during sampling. Defaults to .</dd> 
<dt><b>-r</b></dt> 
<dd>Rescale the host tree so that the root-to-leaf time equals 1.0. All inferred parameters will refer to the new scale. Off by default.</dd> 
<dt><b>-Z</b></dt> 
<dd>Do not print elapsed wall time and CPU time</dd> 
<dt><b>-W</b></dt> 
<dd>Do not print the command line</dd> 
<dt><b>-debuginfo</b></dt> 
<dd>Show misc. info to stderr before iterating. Not shown by default.  </dd>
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
<p><b>primeDLRS</b>(1), <b>primeGEM</b>(1), <b>showtree</b>(1), <b><a href="/docs/linux/man/1-chainsaw/">chainsaw</a></b>(1), <b>reconcile</b>(1), <b>reroot</b>(1), <b>tree2leafnames</b>(1), <b>treesize</b>(1)</p>
