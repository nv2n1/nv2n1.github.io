---
title: "gmx-anaeig(1)"
name: "gmx-anaeig"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-anaeig/"
description: "gmx-anaeig – Analyze eigenvectors/normal modes"
---

<p>gmx-anaeig – Analyze eigenvectors/normal modes</p> <h2>SYNOPSIS</h2>
<pre><code>gmx anaeig [-v [&lt;.trr/.cpt/...&gt;]] [-v2 [&lt;.trr/.cpt/...&gt;]]
           [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]]
           [-n [&lt;.ndx&gt;]] [-eig [&lt;.xvg&gt;]] [-eig2 [&lt;.xvg&gt;]]
           [-comp [&lt;.xvg&gt;]] [-rmsf [&lt;.xvg&gt;]] [-proj [&lt;.xvg&gt;]]
           [-2d [&lt;.xvg&gt;]] [-3d [&lt;.gro/.g96/...&gt;]]
           [-filt [&lt;.xtc/.trr/...&gt;]] [-extr [&lt;.xtc/.trr/...&gt;]]
           [-over [&lt;.xvg&gt;]] [-inpr [&lt;.xpm&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
           [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-[no]w] [-xvg &lt;enum&gt;]
           [-first &lt;int&gt;] [-last &lt;int&gt;] [-skip &lt;int&gt;] [-max &lt;real&gt;]
           [-nframes &lt;int&gt;] [-[no]split] [-[no]entropy]
           [-temp &lt;real&gt;] [-nevskip &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx anaeig</b> analyzes eigenvectors. The eigenvectors can be of a covariance matrix (<i>gmx covar</i>) or of a Normal Modes analysis (<i>gmx nmeig</i>).</p>
<p>When a trajectory is projected on eigenvectors, all structures are fitted to the structure in the eigenvector file, if present, otherwise to the structure in the structure file. When no run input file is supplied, periodicity will not be taken into account. Most analyses are performed on eigenvectors <b>-first</b> to <b>-last</b>, but when <b>-first</b> is set to -1 you will be prompted for a selection.</p>
<p><b>-comp</b>: plot the vector components per atom of eigenvectors <b>-first</b> to <b>-last</b>.</p>
<p><b>-rmsf</b>: plot the RMS fluctuation per atom of eigenvectors <b>-first</b> to <b>-last</b> (requires <b>-eig</b>).</p>
<p><b>-proj</b>: calculate projections of a trajectory on eigenvectors <b>-first</b> to <b>-last</b>. The projections of a trajectory on the eigenvectors of its covariance matrix are called principal components (pc's). It is often useful to check the cosine content of the pc's, since the pc's of random diffusion are cosines with the number of periods equal to half the pc index. The cosine content of the pc's can be calculated with the program <i>gmx analyze</i>.</p>
<p><b>-2d</b>: calculate a 2d projection of a trajectory on eigenvectors <b>-first</b> and <b>-last</b>.</p>
<p><b>-3d</b>: calculate a 3d projection of a trajectory on the first three selected eigenvectors.</p>
<p><b>-filt</b>: filter the trajectory to show only the motion along eigenvectors <b>-first</b> to <b>-last</b>.</p>
<p><b>-extr</b>: calculate the two extreme projections along a trajectory on the average structure and interpolate <b>-nframes</b> frames between them, or set your own extremes with <b>-max</b>. The eigenvector <b>-first</b> will be written unless <b>-first</b> and <b>-last</b> have been set explicitly, in which case all eigenvectors will be written to separate files. Chain identifiers will be added when writing a <i>.pdb</i> file with two or three structures (you can use <b>rasmol -nmrpdb</b> to view such a <i>.pdb</i> file).</p> <h3>Overlap calculations between covariance analysis</h3>
<p><b>Note:</b> the analysis should use the same fitting structure</p>
<p><b>-over</b>: calculate the subspace overlap of the eigenvectors in file <b>-v2</b> with eigenvectors <b>-first</b> to <b>-last</b> in file <b>-v</b>.</p>
<p><b>-inpr</b>: calculate a matrix of inner-products between eigenvectors in files <b>-v</b> and <b>-v2</b>. All eigenvectors of both files will be used unless <b>-first</b> and <b>-last</b> have been set explicitly.</p>
<p>When <b>-v</b> and <b>-v2</b> are given, a single number for the overlap between the covariance matrices is generated. Note that the eigenvalues are by default read from the timestamp field in the eigenvector input files, but when <b>-eig</b>, or <b>-eig2</b> are given, the corresponding eigenvalues are used instead. The formulas are:</p> 
<pre>        difference = sqrt(tr((sqrt(M1) - sqrt(M2))^2))
normalized overlap = 1 - difference/sqrt(tr(M1) + tr(M2))
     shape overlap = 1 - sqrt(tr((sqrt(M1/tr(M1)) - sqrt(M2/tr(M2)))^2))
</pre>
<p>where M1 and M2 are the two covariance matrices and tr is the trace of a matrix. The numbers are proportional to the overlap of the square root of the fluctuations. The normalized overlap is the most useful number, it is 1 for identical matrices and 0 when the sampled subspaces are orthogonal.</p>
<p>When the <b>-entropy</b> flag is given an entropy estimate will be computed based on the Quasiharmonic approach and based on Schlitter's formula.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-v</b> [&lt;.trr/.cpt/...&gt;] (eigenvec.trr)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd> 
<dt><b><b>-v2</b> [&lt;.trr/.cpt/...&gt;] (eigenvec2.trr) (Optional)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-eig</b> [&lt;.xvg&gt;] (eigenval.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-eig2</b> [&lt;.xvg&gt;] (eigenval2.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-comp</b> [&lt;.xvg&gt;] (eigcomp.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-rmsf</b> [&lt;.xvg&gt;] (eigrmsf.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-proj</b> [&lt;.xvg&gt;] (proj.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-2d</b> [&lt;.xvg&gt;] (2dproj.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-3d</b> [&lt;.gro/.g96/...&gt;] (3dproj.pdb) (Optional)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp</dd> 
<dt><b><b>-filt</b> [&lt;.xtc/.trr/...&gt;] (filtered.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-extr</b> [&lt;.xtc/.trr/...&gt;] (extreme.pdb) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-over</b> [&lt;.xvg&gt;] (overlap.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-inpr</b> [&lt;.xpm&gt;] (inprod.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-tu</b> &lt;enum&gt; (ps)</b></dt> 
<dd>Unit for time values: fs, ps, ns, us, ms, s</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-first</b> &lt;int&gt; (1)</b></dt> 
<dd>First eigenvector for analysis (-1 is select)</dd> 
<dt><b><b>-last</b> &lt;int&gt; (-1)</b></dt> 
<dd>Last eigenvector for analysis (-1 is till the last)</dd> 
<dt><b><b>-skip</b> &lt;int&gt; (1)</b></dt> 
<dd>Only analyse every nr-th frame</dd> 
<dt><b><b>-max</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum for projection of the eigenvector on the average structure, max=0 gives the extremes</dd> 
<dt><b><b>-nframes</b> &lt;int&gt; (2)</b></dt> 
<dd>Number of frames for the extremes output</dd> 
<dt><b><b>-[no]split</b> (no)</b></dt> 
<dd>Split eigenvector projections where time is zero</dd> 
<dt><b><b>-[no]entropy</b> (no)</b></dt> 
<dd>Compute entropy according to the Quasiharmonic formula or Schlitter's method.</dd> 
<dt><b><b>-temp</b> &lt;real&gt; (298.15)</b></dt> 
<dd>Temperature for entropy calculations</dd> 
<dt><b><b>-nevskip</b> &lt;int&gt; (6)</b></dt> 
<dd>Number of eigenvalues to skip when computing the entropy due to the quasi harmonic approximation. When you do a rotational and/or translational fit prior to the covariance analysis, you get 3 or 6 eigenvalues that are very close to zero, and which should not be taken into account when computing the entropy.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
