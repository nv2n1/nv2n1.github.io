---
title: "gmx-nmens(1)"
name: "gmx-nmens"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-nmens/"
description: "gmx-nmens – Generate an ensemble of structures from the normal modes"
---

<p>gmx-nmens – Generate an ensemble of structures from the normal modes</p> <h2>SYNOPSIS</h2>
<pre><code>gmx nmens [-v [&lt;.trr/.cpt/...&gt;]] [-e [&lt;.xvg&gt;]] [-s [&lt;.tpr/.gro/...&gt;]]
          [-n [&lt;.ndx&gt;]] [-o [&lt;.xtc/.trr/...&gt;]] [-xvg &lt;enum&gt;]
          [-temp &lt;real&gt;] [-seed &lt;int&gt;] [-num &lt;int&gt;] [-first &lt;int&gt;]
          [-last &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx nmens</b> generates an ensemble around an average structure in a subspace that is defined by a set of normal modes (eigenvectors). The eigenvectors are assumed to be mass-weighted. The position along each eigenvector is randomly taken from a Gaussian distribution with variance kT/eigenvalue.</p>
<p>By default the starting eigenvector is set to 7, since the first six normal modes are the translational and rotational degrees of freedom.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-v</b> [&lt;.trr/.cpt/...&gt;] (eigenvec.trr)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd> 
<dt><b><b>-e</b> [&lt;.xvg&gt;] (eigenval.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xtc/.trr/...&gt;] (ensemble.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-temp</b> &lt;real&gt; (300)</b></dt> 
<dd>Temperature in Kelvin</dd> 
<dt><b><b>-seed</b> &lt;int&gt; (0)</b></dt> 
<dd>Random seed (0 means generate)</dd> 
<dt><b><b>-num</b> &lt;int&gt; (100)</b></dt> 
<dd>Number of structures to generate</dd> 
<dt><b><b>-first</b> &lt;int&gt; (7)</b></dt> 
<dd>First eigenvector to use (-1 is select)</dd> 
<dt><b><b>-last</b> &lt;int&gt; (-1)</b></dt> 
<dd>Last eigenvector to use (-1 is till the last)</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
