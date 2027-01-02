---
title: "clonalorigin(1)"
name: "clonalorigin"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clonalorigin/"
description: "warg – inference of homologous recombination in bacteria using whole genome sequences"
---

<p>warg – inference of homologous recombination in bacteria using whole genome sequences</p> <h2>SYNOPSIS</h2>
<pre><code>warg [OPTIONS] treefile datafile outputfile</code></pre><h2>DESCRIPTION</h2>
<p>Bacteria, unlike us, can reproduce on their own. They do however have mechanisms that transfer DNA between organisms, a process more formally known as recombination. The mechanisms by which recombination takes place have been studied extensively in the laboratory but much remains to be understood concerning how, when and where recombination takes place within natural populations of bacteria and how it helps them to adapt to new environments. ClonalOrigin performs a comparative analysis of the sequences of a sample of bacterial genomes in order to reconstruct the recombination events that have taken place in their ancestry.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b> NUM</dt> 
<dd>Sets the number of pre burn-in iterations (default is 100000)</dd> 
<dt><b>-x</b> NUM</dt> 
<dd>Sets the number of burn-in iterations (default is 100000)</dd> 
<dt><b>-y</b> NUM</dt> 
<dd>Sets the number of iterations after burn-in (default is 100000)</dd> 
<dt><b>-z</b> NUM</dt> 
<dd>Sets the number of iterations between samples (default is 100)</dd> 
<dt><b>-T</b> NUM</dt> 
<dd>Sets the value of theta. Use sNUM instead of NUM for per-site</dd> 
<dt><b>-R</b> NUM</dt> 
<dd>Sets the value of rho. Use sNUM instead of NUM for per-site</dd> 
<dt><b>-D</b> NUM</dt> 
<dd>Sets the value of delta</dd> 
<dt><b>-s</b> NUM</dt> 
<dd>Use given seed to initiate random number generator</dd> 
<dt><b>-S</b> NUM,SEED</dt> 
<dd>Run on a subset of NUM regions determined by seed SEED</dd>
<dd>NUM/NUM/../NUM Run on a specified region(s) given by each NUM.</dd></dl>
<dl> 
<dt><b>-r</b> NUM</dt> 
<dd>Perform r tempered steps between topological updates (default:0)</dd> 
<dt><b>-t</b> NUM</dt> 
<dd>Tempered at &quot;temperature&quot; t for topological updates (default:1.0)</dd> 
<dt><b>-U</b></dt> 
<dd>Start from UPGMA tree, rather than the default random tree.</dd> 
<dt><b>-G</b> NUM</dt> 
<dd>Greedily compute the &quot;best fit&quot; tree, given the recombination observed on the current tree. If NUM is negative and a previous run is provided, the tree is calculated from all observed values. If NUM is positive, a &quot;greedy move&quot; is performed with weight NUM (see <b>-a</b>). Note that this is NOT an MCMC move and causes bias.</dd> 
<dt><b>-a</b> NUM,...,NUM</dt> 
<dd>Set the ELEVEN (real valued) move weightings to the given vector, with weightings separated by commas (NOT SPACES). The weightings need not sum to 1, but must be in the following order:</dd>
<dd>MoveRho (ignored if not needed)</dd> 
 
<dd>MoveDelta (ignored if not needed)</dd> 
 
<dd>MoveTheta (ignored if not needed)</dd> 
 
<dd>MoveRemEdge</dd> 
 
<dd>MoveAddEdge</dd> 
 
<dd>MoveSiteChange</dd> 
 
<dd>MoveTimeChange</dd> 
 
<dd>MoveEdgeChange</dd> 
 
<dd>MoveAgeClonal</dd> 
 
<dd>MoveScaleTree</dd> 
 
<dd>MoveRegraftClonal</dd></dl>
<dl> 
<dt><b>-i</b> NUM,...,NUM</dt> 
<dd>Set the SIX parameters for creating random Recombination Trees under the inference model. The parameters are:</dd>
<dd>N (integer) The number of sequences in the sample (default 10)</dd> 
 
<dd>n_B (integer) The number of block boundaries in the sample (default 8)</dd> 
 
<dd>l_B (integer) The length of each block: L=n_B * l_B (default 500)</dd> 
 
<dd>delta (real) The average length of imports (default 500.0)</dd> 
 
<dd>theta (real) The mutation rate NOT per site (default 100.0)</dd> 
 
<dd>rho (real) The recombination rate NOT per site (default 50.0)</dd></dl>
<dl> 
<dt><b>-f</b></dt> 
<dd>Forbid topology changes, (allowing updates of coalescence times).</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode</dd> 
<dt><b>-h</b></dt> 
<dd>This help message</dd> 
<dt><b>-V</b></dt> 
<dd>Print Version info</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
