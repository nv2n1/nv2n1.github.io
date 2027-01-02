---
title: "gmx-nonbonded-benchmark(1)"
name: "gmx-nonbonded-benchmark"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-nonbonded-benchmark/"
description: "gmx-nonbonded-benchmark – Benchmarking tool for the non-bonded pair kernels."
---

<p>gmx-nonbonded-benchmark – Benchmarking tool for the non-bonded pair kernels.</p> <h2>SYNOPSIS</h2>
<pre><code>gmx nonbonded-benchmark [-o [&lt;.csv&gt;]] [-size &lt;int&gt;] [-nt &lt;int&gt;]
             [-simd &lt;enum&gt;] [-coulomb &lt;enum&gt;]
             [-interactmodifier &lt;enum&gt;] [-[no]table]
             [-combrule &lt;enum&gt;] [-[no]halflj] [-[no]energy]
             [-[no]all] [-cutoff &lt;real&gt;] [-iter &lt;int&gt;]
             [-warmup &lt;int&gt;] [-[no]cycles] [-[no]time]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx nonbonded-benchmark</b> runs benchmarks for one or more so-called Nbnxm non-bonded pair kernels. The non-bonded pair kernels are the most compute intensive part of MD simulations and usually comprise 60 to 90 percent of the runtime. For this reason they are highly optimized and several different setups are available to compute the same physical interactions. In addition, there are different physical treatments of Coulomb interactions and optimizations for atoms without Lennard-Jones interactions. There are also different physical treatments of Lennard-Jones interactions, but only a plain cut-off is supported in this tool, as that is by far the most common treatment. And finally, while force output is always necessary, energy output is only required at certain steps. In total there are 36 relevant combinations of options. The combinations double to 72 when two different SIMD setups are supported. These combinations can be run with a single invocation using the <b>-all</b> option. The behavior of each kernel is affected by caching behavior, which is determined by the hardware used together with the system size and the cut-off radius. The larger the number of atoms per thread, the more L1 cache is needed to avoid L1 cache misses. The cut-off radius mainly affects the data reuse: a larger cut-off results in more data reuse and makes the kernel less sensitive to cache misses.</p>
<p>OpenMP parallelization is used to utilize multiple hardware threads within a compute node. In these benchmarks there is no interaction between threads, apart from starting and closing a single OpenMP parallel region per iteration. Additionally, threads interact through sharing and evicting data from shared caches. The number of threads to use is set with the <b>-nt</b> option. Thread affinity is important, especially with SMT and shared caches. Affinities can be set through the OpenMP library using the GOMP_CPU_AFFINITY environment variable.</p>
<p>The benchmark tool times one or more kernels by running them repeatedly for a number of iterations set by the <b>-iter</b> option. An initial kernel call is done to avoid additional initial cache misses. Times are recording in cycles read from efficient, high accuracy counters in the CPU. Note that these often do not correspond to actual clock cycles. For each kernel, the tool reports the total number of cycles, cycles per iteration, and (total and useful) pair interactions per cycle. Because a cluster pair list is used instead of an atom pair list, interactions are also computed for some atom pairs that are beyond the cut-off distance. These pairs are not useful (except for additional buffering, but that is not of interest here), only a side effect of the cluster-pair setup. The SIMD 2xMM kernel has a higher useful pair ratio then the 4xM kernel due to a smaller cluster size, but a lower total pair throughput. It is best to run this, or for that matter any, benchmark with locked CPU clocks, as thermal throttling can significantly affect performance. If that is not an option, the <b>-warmup</b> option can be used to run initial, untimed iterations to warm up the processor.</p>
<p>The most relevant regime is between 0.1 to 1 millisecond per iteration. Thus it is useful to run with system sizes that cover both ends of this regime.</p>
<p>The <b>-simd</b> and <b>-table</b> options select different implementations to compute the same physics. The choice of these options should ideally be optimized for the target hardware. Historically, we only found tabulated Ewald correction to be useful on 2-wide SIMD or 4-wide SIMD without FMA support. As all modern architectures are wider and support FMA, we do not use tables by default. The only exceptions are kernels without SIMD, which only support tables. Options <b>-coulomb</b>, <b>-combrule</b>, <b>-interactmodifier</b> and <b>-halflj</b> depend on the force field and composition of the simulated system. The optimization of computing Lennard-Jones interactions for only half of the atoms in a cluster is useful for water, which does not use Lennard-Jones on hydrogen atoms in most water models. In the MD engine, any clusters where at most half of the atoms have LJ interactions will automatically use this kernel. And finally, the <b>-energy</b> option selects the computation of energies, which are usually only needed infrequently.</p> <h2>OPTIONS</h2>
<p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.csv&gt;] (nonbonded-benchmark.csv) (Optional)</b></dt> 
<dd>Also output results in csv format</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-size</b> &lt;int&gt; (1)</b></dt> 
<dd>The system size is 3000 atoms times this value</dd> 
<dt><b><b>-nt</b> &lt;int&gt; (1)</b></dt> 
<dd>The number of OpenMP threads to use</dd> 
<dt><b><b>-simd</b> &lt;enum&gt; (auto)</b></dt> 
<dd>SIMD type, auto runs all supported SIMD setups or no SIMD when SIMD is not supported: auto, no, 4xm, 2xmm</dd> 
<dt><b><b>-coulomb</b> &lt;enum&gt; (ewald)</b></dt> 
<dd>The functional form for the Coulomb interactions: ewald, reaction-field</dd> 
<dt><b><b>-interactmodifier</b> &lt;enum&gt; (PotShift)</b></dt> 
<dd>The Coulomb / VdW interaction modifier. Reported under the 'intmod.' column: PotShift, PotSwitch, ForceSwitch</dd> 
<dt><b><b>-[no]table</b> (no)</b></dt> 
<dd>Use lookup table for Ewald correction instead of analytical</dd> 
<dt><b><b>-combrule</b> &lt;enum&gt; (geometric)</b></dt> 
<dd>The LJ combination rule. Reported under the 'comb.' column: geometric, lb, none</dd> 
<dt><b><b>-[no]halflj</b> (no)</b></dt> 
<dd>Use optimization for LJ on half of the atoms. Reported under the 'LJ' column</dd> 
<dt><b><b>-[no]energy</b> (no)</b></dt> 
<dd>Compute energies in addition to forces</dd> 
<dt><b><b>-[no]all</b> (no)</b></dt> 
<dd>Run all 36 combinations of options for coulomb, halflj, combrule, interactmodifier</dd> 
<dt><b><b>-cutoff</b> &lt;real&gt; (1)</b></dt> 
<dd>Pair-list and interaction cut-off distance</dd> 
<dt><b><b>-iter</b> &lt;int&gt; (100)</b></dt> 
<dd>The number of iterations for each kernel</dd> 
<dt><b><b>-warmup</b> &lt;int&gt; (0)</b></dt> 
<dd>The number of iterations for initial warmup</dd> 
<dt><b><b>-[no]cycles</b> (no)</b></dt> 
<dd>Report cycles/pair instead of pairs/cycle</dd> 
<dt><b><b>-[no]time</b> (no)</b></dt> 
<dd>Report micro-seconds instead of cycles</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
