---
title: "gmx-dump(1)"
name: "gmx-dump"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-dump/"
description: "gmx-dump – Make binary files human readable"
---

<p>gmx-dump – Make binary files human readable</p> <h2>SYNOPSIS</h2>
<pre><code>gmx dump [-s &lt;.tpr&gt;] [-f &lt;.xtc/.trr/...&gt;] [-e &lt;.edr&gt;] [-cp &lt;.cpt&gt;]
         [-p &lt;.top&gt;] [-mtx &lt;.mtx&gt;] [-om &lt;.mdp&gt;] [-[no]nr]
         [-[no]param] [-[no]sys] [-[no]orgir]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx dump</b> reads a run input file (<i>.tpr</i>), a trajectory (<i>.trr</i>/<i>.xtc</i>/<b>tng</b>), an energy file (<i>.edr</i>), a checkpoint file (<i>.cpt</i>) or topology file (<i>.top</i>) and prints that to standard output in a readable format. This program is essential for checking your run input file in case of problems.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> &lt;.tpr&gt; (Optional)</b></dt> 
<dd>Run input file to dump</dd> 
<dt><b><b>-f</b> &lt;.xtc/.trr/...&gt; (Optional)</b></dt> 
<dd>Trajectory file to dump: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-e</b> &lt;.edr&gt; (Optional)</b></dt> 
<dd>Energy file to dump</dd> 
<dt><b><b>-cp</b> &lt;.cpt&gt; (Optional)</b></dt> 
<dd>Checkpoint file to dump</dd> 
<dt><b><b>-p</b> &lt;.top&gt; (Optional)</b></dt> 
<dd>Topology file to dump</dd> 
<dt><b><b>-mtx</b> &lt;.mtx&gt; (Optional)</b></dt> 
<dd>Hessian matrix to dump</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-om</b> &lt;.mdp&gt; (Optional)</b></dt> 
<dd>grompp input file from run input file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-[no]nr</b> (yes)</b></dt> 
<dd>Show index numbers in output (leaving them out makes comparison easier, but creates a useless topology)</dd> 
<dt><b><b>-[no]param</b> (no)</b></dt> 
<dd>Show parameters for each bonded interaction (for comparing dumps, it is useful to combine this with -nonr)</dd> 
<dt><b><b>-[no]sys</b> (no)</b></dt> 
<dd>List the atoms and bonded interactions for the whole system instead of for each molecule type</dd> 
<dt><b><b>-[no]orgir</b> (no)</b></dt> 
<dd>Show input parameters from tpr as they were written by the version that produced the file, instead of how the current version reads them</dd>
</dl><h2>KNOWN ISSUES</h2> <dl> 
<dt>•</dt> 
<dd>The <i>.mdp</i> file produced by <b>-om</b> can not be read by grompp.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
