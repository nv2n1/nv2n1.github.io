---
title: "gmx-bar(1)"
name: "gmx-bar"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-bar/"
description: "gmx-bar – Calculate free energy difference estimates through Bennett's acceptance ratio"
---

<p>gmx-bar – Calculate free energy difference estimates through Bennett's acceptance ratio</p> <h2>SYNOPSIS</h2>
<pre><code>gmx bar [-f [&lt;.xvg&gt; [...]]] [-g [&lt;.edr&gt; [...]]] [-o [&lt;.xvg&gt;]]
        [-oi [&lt;.xvg&gt;]] [-oh [&lt;.xvg&gt;]] [-[no]w] [-xvg &lt;enum&gt;]
        [-b &lt;real&gt;] [-e &lt;real&gt;] [-temp &lt;real&gt;] [-prec &lt;int&gt;]
        [-nbmin &lt;int&gt;] [-nbmax &lt;int&gt;] [-nbin &lt;int&gt;] [-[no]extp]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx bar</b> calculates free energy difference estimates through Bennett's acceptance ratio method (BAR). It also automatically adds series of individual free energies obtained with BAR into a combined free energy estimate.</p>
<p>Every individual BAR free energy difference relies on two simulations at different states: say state A and state B, as controlled by a parameter, lambda (see the <i>.mdp</i> parameter <b>init_lambda</b>). The BAR method calculates a ratio of weighted average of the Hamiltonian difference of state B given state A and vice versa. The energy differences to the other state must be calculated explicitly during the simulation. This can be done with the <i>.mdp</i> option <b>foreign_lambda</b>.</p>
<p>Input option <b>-f</b> expects multiple <b>dhdl.xvg</b> files. Two types of input files are supported:</p> <ul> <li>Files with more than one <i>y</i>-value. The files should have columns with dH/dlambda and Deltalambda. The lambda values are inferred from the legends: lambda of the simulation from the legend of dH/dlambda and the foreign lambda values from the legends of Delta H</li> <li>Files with only one <i>y</i>-value. Using the <b>-extp</b> option for these files, it is assumed that the <i>y</i>-value is dH/dlambda and that the Hamiltonian depends linearly on lambda. The lambda value of the simulation is inferred from the subtitle (if present), otherwise from a number in the subdirectory in the file name.</li>
</ul>
<p>The lambda of the simulation is parsed from <b>dhdl.xvg</b> file's legend containing the string 'dH', the foreign lambda values from the legend containing the capitalized letters 'D' and 'H'. The temperature is parsed from the legend line containing 'T ='.</p>
<p>The input option <b>-g</b> expects multiple <i>.edr</i> files. These can contain either lists of energy differences (see the <i>.mdp</i> option <b>separate_dhdl_file</b>), or a series of histograms (see the <i>.mdp</i> options <b>dh_hist_size</b> and <b>dh_hist_spacing</b>). The temperature and lambda values are automatically deduced from the <b>ener.edr</b> file.</p>
<p>In addition to the <i>.mdp</i> option <b>foreign_lambda</b>, the energy difference can also be extrapolated from the dH/dlambda values. This is done with the``-extp`` option, which assumes that the system's Hamiltonian depends linearly on lambda, which is not normally the case.</p>
<p>The free energy estimates are determined using BAR with bisection, with the precision of the output set with <b>-prec</b>. An error estimate taking into account time correlations is made by splitting the data into blocks and determining the free energy differences over those blocks and assuming the blocks are independent. The final error estimate is determined from the average variance over 5 blocks. A range of block numbers for error estimation can be provided with the options <b>-nbmin</b> and <b>-nbmax</b>.</p>
<p><b>gmx bar</b> tries to aggregate samples with the same 'native' and 'foreign' lambda values, but always assumes independent samples. <b>Note</b> that when aggregating energy differences/derivatives with different sampling intervals, this is almost certainly not correct. Usually subsequent energies are correlated and different time intervals mean different degrees of correlation between samples.</p>
<p>The results are split in two parts: the last part contains the final results in kJ/mol, together with the error estimate for each part and the total. The first part contains detailed free energy difference estimates and phase space overlap measures in units of kT (together with their computed error estimate). The printed values are:</p> <ul> <li>lam_A: the lambda values for point A.</li> <li>lam_B: the lambda values for point B.</li> <li>DG: the free energy estimate.</li> <li>s_A: an estimate of the relative entropy of B in A.</li> <li>s_B: an estimate of the relative entropy of A in B.</li> <li>stdev: an estimate expected per-sample standard deviation.</li>
</ul>
<p>The relative entropy of both states in each other's ensemble can be interpreted as a measure of phase space overlap: the relative entropy s_A of the work samples of lambda_B in the ensemble of lambda_A (and vice versa for s_B), is a measure of the 'distance' between Boltzmann distributions of the two states, that goes to zero for identical distributions. See Wu &amp; Kofke, J. Chem. Phys. 123 084109 (2005) for more information.</p>
<p>The estimate of the expected per-sample standard deviation, as given in Bennett's original BAR paper: Bennett, J. Comp. Phys. 22, p 245 (1976). Eq. 10 therein gives an estimate of the quality of sampling (not directly of the actual statistical error, because it assumes independent samples).</p>
<p>To get a visual estimate of the phase space overlap, use the <b>-oh</b> option to write series of histograms, together with the <b>-nbin</b> option.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xvg&gt; [...]] (dhdl.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-g</b> [&lt;.edr&gt; [...]] (ener.edr) (Optional)</b></dt> 
<dd>Energy file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (bar.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oi</b> [&lt;.xvg&gt;] (barint.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oh</b> [&lt;.xvg&gt;] (histogram.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-b</b> &lt;real&gt; (0)</b></dt> 
<dd>Begin time for BAR</dd> 
<dt><b><b>-e</b> &lt;real&gt; (-1)</b></dt> 
<dd>End time for BAR</dd> 
<dt><b><b>-temp</b> &lt;real&gt; (-1)</b></dt> 
<dd>Temperature (K)</dd> 
<dt><b><b>-prec</b> &lt;int&gt; (2)</b></dt> 
<dd>The number of digits after the decimal point</dd> 
<dt><b><b>-nbmin</b> &lt;int&gt; (5)</b></dt> 
<dd>Minimum number of blocks for error estimation</dd> 
<dt><b><b>-nbmax</b> &lt;int&gt; (5)</b></dt> 
<dd>Maximum number of blocks for error estimation</dd> 
<dt><b><b>-nbin</b> &lt;int&gt; (100)</b></dt> 
<dd>Number of bins for histogram output</dd> 
<dt><b><b>-[no]extp</b> (no)</b></dt> 
<dd>Whether to linearly extrapolate dH/dl values to use as energies</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
