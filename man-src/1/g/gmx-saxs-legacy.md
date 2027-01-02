---
title: "gmx-saxs-legacy(1)"
name: "gmx-saxs-legacy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-saxs-legacy/"
description: "gmx-saxs-legacy – Compute small angle X-ray scattering spectra"
---

<p>gmx-saxs-legacy – Compute small angle X-ray scattering spectra</p> <h2>SYNOPSIS</h2>
<pre><code>gmx saxs-legacy [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]]
             [-n [&lt;.ndx&gt;]] [-d [&lt;.dat&gt;]] [-sq [&lt;.xvg&gt;]] [-b &lt;time&gt;]
             [-e &lt;time&gt;] [-dt &lt;time&gt;] [-xvg &lt;enum&gt;] [-ng &lt;int&gt;]
             [-startq &lt;real&gt;] [-endq &lt;real&gt;] [-energy &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx saxs-legacy</b> calculates SAXS structure factors for given index groups based on Cromer's method. Both topology and trajectory files are required.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-d</b> [&lt;.dat&gt;] (sfactor.dat) (Optional)</b></dt> 
<dd>Generic data file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-sq</b> [&lt;.xvg&gt;] (sq.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-ng</b> &lt;int&gt; (1)</b></dt> 
<dd>Number of groups to compute SAXS</dd> 
<dt><b><b>-startq</b> &lt;real&gt; (0)</b></dt> 
<dd>Starting q (1/nm)</dd> 
<dt><b><b>-endq</b> &lt;real&gt; (60)</b></dt> 
<dd>Ending q (1/nm)</dd> 
<dt><b><b>-energy</b> &lt;real&gt; (12)</b></dt> 
<dd>Energy of the incoming X-ray (keV)</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
