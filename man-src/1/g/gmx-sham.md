---
title: "gmx-sham(1)"
name: "gmx-sham"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-sham/"
description: "gmx-sham – Compute free energies or other histograms from histograms"
---

<p>gmx-sham – Compute free energies or other histograms from histograms</p> <h2>SYNOPSIS</h2>
<pre><code>gmx sham [-f [&lt;.xvg&gt;]] [-ge [&lt;.xvg&gt;]] [-ene [&lt;.xvg&gt;]] [-dist [&lt;.xvg&gt;]]
         [-histo [&lt;.xvg&gt;]] [-bin [&lt;.ndx&gt;]] [-lp [&lt;.xpm&gt;]]
         [-ls [&lt;.xpm&gt;]] [-lsh [&lt;.xpm&gt;]] [-lss [&lt;.xpm&gt;]]
         [-ls3 [&lt;.pdb&gt;]] [-g [&lt;.log&gt;]] [-[no]w] [-xvg &lt;enum&gt;]
         [-[no]time] [-b &lt;real&gt;] [-e &lt;real&gt;] [-ttol &lt;real&gt;]
         [-n &lt;int&gt;] [-[no]d] [-[no]sham] [-tsham &lt;real&gt;]
         [-pmin &lt;real&gt;] [-dim &lt;vector&gt;] [-ngrid &lt;vector&gt;]
         [-xmin &lt;vector&gt;] [-xmax &lt;vector&gt;] [-pmax &lt;real&gt;]
         [-gmax &lt;real&gt;] [-emin &lt;real&gt;] [-emax &lt;real&gt;]
         [-nlevels &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx sham</b> makes multi-dimensional free-energy, enthalpy and entropy plots. <b>gmx sham</b> reads one or more <i>.xvg</i> files and analyzes data sets. The basic purpose of <b>gmx sham</b> is to plot Gibbs free energy landscapes (option <b>-ls</b>) by Bolzmann inverting multi-dimensional histograms (option <b>-lp</b>), but it can also make enthalpy (option <b>-lsh</b>) and entropy (option <b>-lss</b>) plots. The histograms can be made for any quantities the user supplies. A line in the input file may start with a time (see option <b>-time</b>) and any number of <i>y</i>-values may follow. Multiple sets can also be read when they are separated by &amp; (option <b>-n</b>), in this case only one <i>y</i>-value is read from each line. All lines starting with # and @ are skipped.</p>
<p>Option <b>-ge</b> can be used to supply a file with free energies when the ensemble is not a Boltzmann ensemble, but needs to be biased by this free energy. One free energy value is required for each (multi-dimensional) data point in the <b>-f</b> input.</p>
<p>Option <b>-ene</b> can be used to supply a file with energies. These energies are used as a weighting function in the single histogram analysis method by Kumar et al. When temperatures are supplied (as a second column in the file), an experimental weighting scheme is applied. In addition the vales are used for making enthalpy and entropy plots.</p>
<p>With option <b>-dim</b>, dimensions can be gives for distances. When a distance is 2- or 3-dimensional, the circumference or surface sampled by two particles increases with increasing distance. Depending on what one would like to show, one can choose to correct the histogram and free-energy for this volume effect. The probability is normalized by r and r^2 for dimensions of 2 and 3, respectively. A value of -1 is used to indicate an angle in degrees between two vectors: a sin(angle) normalization will be applied. <b>Note</b> that for angles between vectors the inner-product or cosine is the natural quantity to use, as it will produce bins of the same volume.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xvg&gt;] (graph.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ge</b> [&lt;.xvg&gt;] (gibbs.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ene</b> [&lt;.xvg&gt;] (esham.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-dist</b> [&lt;.xvg&gt;] (ener.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-histo</b> [&lt;.xvg&gt;] (edist.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-bin</b> [&lt;.ndx&gt;] (bindex.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-lp</b> [&lt;.xpm&gt;] (prob.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-ls</b> [&lt;.xpm&gt;] (gibbs.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-lsh</b> [&lt;.xpm&gt;] (enthalpy.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-lss</b> [&lt;.xpm&gt;] (entropy.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-ls3</b> [&lt;.pdb&gt;] (gibbs3.pdb) (Optional)</b></dt> 
<dd>Protein data bank file</dd> 
<dt><b><b>-g</b> [&lt;.log&gt;] (shamlog.log) (Optional)</b></dt> 
<dd>Log file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-[no]time</b> (yes)</b></dt> 
<dd>Expect a time in the input</dd> 
<dt><b><b>-b</b> &lt;real&gt; (-1)</b></dt> 
<dd>First time to read from set</dd> 
<dt><b><b>-e</b> &lt;real&gt; (-1)</b></dt> 
<dd>Last time to read from set</dd> 
<dt><b><b>-ttol</b> &lt;real&gt; (0)</b></dt> 
<dd>Tolerance on time in appropriate units (usually ps)</dd> 
<dt><b><b>-n</b> &lt;int&gt; (1)</b></dt> 
<dd>Read this number of sets separated by lines containing only an ampersand</dd> 
<dt><b><b>-[no]d</b> (no)</b></dt> 
<dd>Use the derivative</dd> 
<dt><b><b>-[no]sham</b> (yes)</b></dt> 
<dd>Turn off energy weighting even if energies are given</dd> 
<dt><b><b>-tsham</b> &lt;real&gt; (298.15)</b></dt> 
<dd>Temperature for single histogram analysis</dd> 
<dt><b><b>-pmin</b> &lt;real&gt; (0)</b></dt> 
<dd>Minimum probability. Anything lower than this will be set to zero</dd> 
<dt><b><b>-dim</b> &lt;vector&gt; (1 1 1)</b></dt> 
<dd>Dimensions for distances, used for volume correction (max 3 values, dimensions &gt; 3 will get the same value as the last)</dd> 
<dt><b><b>-ngrid</b> &lt;vector&gt; (32 32 32)</b></dt> 
<dd>Number of bins for energy landscapes (max 3 values, dimensions &gt; 3 will get the same value as the last)</dd> 
<dt><b><b>-xmin</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>Minimum for the axes in energy landscape (see above for &gt; 3 dimensions)</dd> 
<dt><b><b>-xmax</b> &lt;vector&gt; (1 1 1)</b></dt> 
<dd>Maximum for the axes in energy landscape (see above for &gt; 3 dimensions)</dd> 
<dt><b><b>-pmax</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum probability in output, default is calculate</dd> 
<dt><b><b>-gmax</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum free energy in output, default is calculate</dd> 
<dt><b><b>-emin</b> &lt;real&gt; (0)</b></dt> 
<dd>Minimum enthalpy in output, default is calculate</dd> 
<dt><b><b>-emax</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum enthalpy in output, default is calculate</dd> 
<dt><b><b>-nlevels</b> &lt;int&gt; (25)</b></dt> 
<dd>Number of levels for energy landscape</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
