---
title: "gmx-lie(1)"
name: "gmx-lie"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-lie/"
description: "gmx-lie – Estimate free energy from linear combinations"
---

<p>gmx-lie – Estimate free energy from linear combinations</p> <h2>SYNOPSIS</h2>
<pre><code>gmx lie [-f [&lt;.edr&gt;]] [-o [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;]
        [-[no]w] [-xvg &lt;enum&gt;] [-Elj &lt;real&gt;] [-Eqq &lt;real&gt;]
        [-Clj &lt;real&gt;] [-Cqq &lt;real&gt;] [-ligand &lt;string&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx lie</b> computes a free energy estimate based on an energy analysis from nonbonded energies. One needs an energy file with the following components: Coul-(A-B) LJ-SR (A-B) etc.</p>
<p>To utilize <b>g_lie</b> correctly, two simulations are required: one with the molecule of interest bound to its receptor and one with the molecule in water. Both need to utilize <b>energygrps</b> such that Coul-SR(A-B), LJ-SR(A-B), etc. terms are written to the <i>.edr</i> file. Values from the molecule-in-water simulation are necessary for supplying suitable values for -Elj and -Eqq.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.edr&gt;] (ener.edr)</b></dt> 
<dd>Energy file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (lie.xvg)</b></dt> 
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
<dt><b><b>-Elj</b> &lt;real&gt; (0)</b></dt> 
<dd>Lennard-Jones interaction between ligand and solvent</dd> 
<dt><b><b>-Eqq</b> &lt;real&gt; (0)</b></dt> 
<dd>Coulomb interaction between ligand and solvent</dd> 
<dt><b><b>-Clj</b> &lt;real&gt; (0.181)</b></dt> 
<dd>Factor in the LIE equation for Lennard-Jones component of energy</dd> 
<dt><b><b>-Cqq</b> &lt;real&gt; (0.5)</b></dt> 
<dd>Factor in the LIE equation for Coulomb component of energy</dd> 
<dt><b><b>-ligand</b> &lt;string&gt; (none)</b></dt> 
<dd>Name of the ligand in the energy file</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
