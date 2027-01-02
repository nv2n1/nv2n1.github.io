---
title: "gmx-sans-legacy(1)"
name: "gmx-sans-legacy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-sans-legacy/"
description: "gmx-sans-legacy – Compute small angle neutron scattering spectra"
---

<p>gmx-sans-legacy – Compute small angle neutron scattering spectra</p> <h2>SYNOPSIS</h2>
<pre><code>gmx sans-legacy [-s [&lt;.tpr&gt;]] [-f [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]]
             [-d [&lt;.dat&gt;]] [-pr [&lt;.xvg&gt;]] [-sq [&lt;.xvg&gt;]]
             [-prframe [&lt;.xvg&gt;]] [-sqframe [&lt;.xvg&gt;]] [-b &lt;time&gt;]
             [-e &lt;time&gt;] [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-xvg &lt;enum&gt;]
             [-mode &lt;enum&gt;] [-mcover &lt;real&gt;] [-[no]pbc]
             [-startq &lt;real&gt;] [-endq &lt;real&gt;] [-qstep &lt;real&gt;]
             [-seed &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx sans-legacy</b> computes SANS spectra using Debye formula. It currently uses topology file (since it need to assign element for each atom).</p>
<p>Parameters:</p>
<p><b>-pr</b> Computes normalized g(r) function averaged over trajectory</p>
<p><b>-prframe</b> Computes normalized g(r) function for each frame</p>
<p><b>-sq</b> Computes SANS intensity curve averaged over trajectory</p>
<p><b>-sqframe</b> Computes SANS intensity curve for each frame</p>
<p><b>-startq</b> Starting q value in nm</p>
<p><b>-endq</b> Ending q value in nm</p>
<p><b>-qstep</b> Stepping in q space</p>
<p>Note: When using Debye direct method computational cost increases as 1/2 * N * (N - 1) where N is atom number in group of interest.</p>
<p>WARNING: If sq or pr specified this tool can produce large number of files! Up to two times larger than number of frames!</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-d</b> [&lt;.dat&gt;] (nsfactor.dat) (Optional)</b></dt> 
<dd>Generic data file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-pr</b> [&lt;.xvg&gt;] (pr.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-sq</b> [&lt;.xvg&gt;] (sq.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-prframe</b> [&lt;.xvg&gt;] (prframe.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-sqframe</b> [&lt;.xvg&gt;] (sqframe.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-tu</b> &lt;enum&gt; (ps)</b></dt> 
<dd>Unit for time values: fs, ps, ns, us, ms, s</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-mode</b> &lt;enum&gt; (direct)</b></dt> 
<dd>Mode for sans spectra calculation: direct, mc</dd> 
<dt><b><b>-mcover</b> &lt;real&gt; (-1)</b></dt> 
<dd>Monte-Carlo coverage should be -1(default) or (0,1]</dd> 
<dt><b><b>-[no]pbc</b> (yes)</b></dt> 
<dd>Use periodic boundary conditions for computing distances</dd> 
<dt><b><b>-startq</b> &lt;real&gt; (0)</b></dt> 
<dd>Starting q (1/nm)</dd> 
<dt><b><b>-endq</b> &lt;real&gt; (2)</b></dt> 
<dd>Ending q (1/nm)</dd> 
<dt><b><b>-qstep</b> &lt;real&gt; (0.01)</b></dt> 
<dd>Stepping in q (1/nm)</dd> 
<dt><b><b>-seed</b> &lt;int&gt; (0)</b></dt> 
<dd>Random seed for Monte-Carlo</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
