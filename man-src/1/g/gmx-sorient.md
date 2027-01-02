---
title: "gmx-sorient(1)"
name: "gmx-sorient"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-sorient/"
description: "gmx-sorient – Analyze solvent orientation around solutes"
---

<p>gmx-sorient – Analyze solvent orientation around solutes</p> <h2>SYNOPSIS</h2>
<pre><code>gmx sorient [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
            [-o [&lt;.xvg&gt;]] [-no [&lt;.xvg&gt;]] [-ro [&lt;.xvg&gt;]]
            [-co [&lt;.xvg&gt;]] [-rc [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
            [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-[no]com] [-[no]v23]
            [-rmin &lt;real&gt;] [-rmax &lt;real&gt;] [-cbin &lt;real&gt;]
            [-rbin &lt;real&gt;] [-[no]pbc]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx sorient</b> analyzes solvent orientation around solutes. It calculates two angles between the vector from one or more reference positions to the first atom of each solvent molecule:</p> <ul> <li>theta_1: the angle with the vector from the first atom of the solvent molecule to the midpoint between atoms 2 and 3.</li> <li>theta_2: the angle with the normal of the solvent plane, defined by the same three atoms, or, when the option <b>-v23</b> is set, the angle with the vector between atoms 2 and 3.</li>
</ul>
<p>The reference can be a set of atoms or the center of mass of a set of atoms. The group of solvent atoms should consist of 3 atoms per solvent molecule. Only solvent molecules between <b>-rmin</b> and <b>-rmax</b> are considered for <b>-o</b> and <b>-no</b> each frame.</p>
<p><b>-o</b>: distribution of cos(theta_1) for rmin&lt;=r&lt;=rmax.</p>
<p><b>-no</b>: distribution of cos(theta_2) for rmin&lt;=r&lt;=rmax.</p>
<p><b>-ro</b>: &lt;cos(theta_1)&gt; and &lt;3cos(^2theta_2)-1&gt; as a function of the distance.</p>
<p><b>-co</b>: the sum over all solvent molecules within distance r of cos(theta_1) and 3cos(^2(theta_2)-1) as a function of r.</p>
<p><b>-rc</b>: the distribution of the solvent molecules as a function of r</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (sori.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-no</b> [&lt;.xvg&gt;] (snor.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ro</b> [&lt;.xvg&gt;] (sord.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-co</b> [&lt;.xvg&gt;] (scum.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-rc</b> [&lt;.xvg&gt;] (scount.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-[no]com</b> (no)</b></dt> 
<dd>Use the center of mass as the reference position</dd> 
<dt><b><b>-[no]v23</b> (no)</b></dt> 
<dd>Use the vector between atoms 2 and 3</dd> 
<dt><b><b>-rmin</b> &lt;real&gt; (0)</b></dt> 
<dd>Minimum distance (nm)</dd> 
<dt><b><b>-rmax</b> &lt;real&gt; (0.5)</b></dt> 
<dd>Maximum distance (nm)</dd> 
<dt><b><b>-cbin</b> &lt;real&gt; (0.02)</b></dt> 
<dd>Binwidth for the cosine</dd> 
<dt><b><b>-rbin</b> &lt;real&gt; (0.02)</b></dt> 
<dd>Binwidth for r (nm)</dd> 
<dt><b><b>-[no]pbc</b> (no)</b></dt> 
<dd>Check PBC for the center of mass calculation. Only necessary when your reference group consists of several molecules.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
