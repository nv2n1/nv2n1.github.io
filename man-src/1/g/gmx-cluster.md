---
title: "gmx-cluster(1)"
name: "gmx-cluster"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-cluster/"
description: "gmx-cluster – Cluster structures"
---

<p>gmx-cluster – Cluster structures</p> <h2>SYNOPSIS</h2>
<pre><code>gmx cluster [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
            [-dm [&lt;.xpm&gt;]] [-om [&lt;.xpm&gt;]] [-o [&lt;.xpm&gt;]] [-g [&lt;.log&gt;]]
            [-dist [&lt;.xvg&gt;]] [-ev [&lt;.xvg&gt;]] [-conv [&lt;.xvg&gt;]]
            [-sz [&lt;.xvg&gt;]] [-tr [&lt;.xpm&gt;]] [-ntr [&lt;.xvg&gt;]]
            [-clid [&lt;.xvg&gt;]] [-cl [&lt;.xtc/.trr/...&gt;]]
            [-clndx [&lt;.ndx&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;]
            [-tu &lt;enum&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-[no]dista]
            [-nlevels &lt;int&gt;] [-cutoff &lt;real&gt;] [-[no]fit]
            [-max &lt;real&gt;] [-skip &lt;int&gt;] [-[no]av] [-wcl &lt;int&gt;]
            [-nst &lt;int&gt;] [-rmsmin &lt;real&gt;] [-method &lt;enum&gt;]
            [-minstruct &lt;int&gt;] [-[no]binary] [-M &lt;int&gt;] [-P &lt;int&gt;]
            [-seed &lt;int&gt;] [-niter &lt;int&gt;] [-nrandom &lt;int&gt;]
            [-kT &lt;real&gt;] [-[no]pbc]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx cluster</b> can cluster structures using several different methods. Distances between structures can be determined from a trajectory or read from an <i>.xpm</i> matrix file with the <b>-dm</b> option. RMS deviation after fitting or RMS deviation of atom-pair distances can be used to define the distance between structures.</p>
<p>single linkage: add a structure to a cluster when its distance to any element of the cluster is less than <b>cutoff</b>.</p>
<p>Jarvis Patrick: add a structure to a cluster when this structure and a structure in the cluster have each other as neighbors and they have a least <b>P</b> neighbors in common. The neighbors of a structure are the M closest structures or all structures within <b>cutoff</b>.</p>
<p>Monte Carlo: reorder the RMSD matrix using Monte Carlo such that the order of the frames is using the smallest possible increments. With this it is possible to make a smooth animation going from one structure to another with the largest possible (e.g.) RMSD between them, however the intermediate steps should be as small as possible. Applications could be to visualize a potential of mean force ensemble of simulations or a pulling simulation. Obviously the user has to prepare the trajectory well (e.g. by not superimposing frames). The final result can be inspect visually by looking at the matrix <i>.xpm</i> file, which should vary smoothly from bottom to top.</p>
<p>diagonalization: diagonalize the RMSD matrix.</p>
<p>gromos: use algorithm as described in Daura <i>et al.</i> (<i>Angew. Chem. Int. Ed.</i> <b>1999</b>, <i>38</i>, pp 236-240). Count number of neighbors using cut-off, take structure with largest number of neighbors with all its neighbors as cluster and eliminate it from the pool of clusters. Repeat for remaining structures in pool.</p>
<p>When the clustering algorithm assigns each structure to exactly one cluster (single linkage, Jarvis Patrick and gromos) and a trajectory file is supplied, the structure with the smallest average distance to the others or the average structure or all structures for each cluster will be written to a trajectory file. When writing all structures, separate numbered files are made for each cluster.</p>
<p>Two output files are always written:</p> <ul> <li><b>-o</b> writes the RMSD values in the upper left half of the matrix and a graphical depiction of the clusters in the lower right half When <b>-minstruct</b> = 1 the graphical depiction is black when two structures are in the same cluster. When <b>-minstruct</b> &gt; 1 different colors will be used for each cluster.</li> <li><b>-g</b> writes information on the options used and a detailed list of all clusters and their members.</li>
</ul>
<p>Additionally, a number of optional output files can be written:</p> <ul> <li><b>-dist</b> writes the RMSD distribution.</li> <li><b>-ev</b> writes the eigenvectors of the RMSD matrix diagonalization.</li> <li><b>-sz</b> writes the cluster sizes.</li> <li><b>-tr</b> writes a matrix of the number transitions between cluster pairs.</li> <li><b>-ntr</b> writes the total number of transitions to or from each cluster.</li> <li><b>-clid</b> writes the cluster number as a function of time.</li> <li><b>-clndx</b> writes the frame numbers corresponding to the clusters to the specified index file to be read into trjconv.</li> <li><b>-cl</b> writes average (with option <b>-av</b>) or central structure of each cluster or writes numbered files with cluster members for a selected set of clusters (with option <b>-wcl</b>, depends on <b>-nst</b> and <b>-rmsmin</b>). The center of a cluster is the structure with the smallest average RMSD from all other structures of the cluster.</li>
</ul>
<h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-dm</b> [&lt;.xpm&gt;] (rmsd.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-om</b> [&lt;.xpm&gt;] (rmsd-raw.xpm)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-o</b> [&lt;.xpm&gt;] (rmsd-clust.xpm)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-g</b> [&lt;.log&gt;] (cluster.log)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-dist</b> [&lt;.xvg&gt;] (rmsd-dist.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ev</b> [&lt;.xvg&gt;] (rmsd-eig.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-conv</b> [&lt;.xvg&gt;] (mc-conv.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-sz</b> [&lt;.xvg&gt;] (clust-size.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-tr</b> [&lt;.xpm&gt;] (clust-trans.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-ntr</b> [&lt;.xvg&gt;] (clust-trans.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-clid</b> [&lt;.xvg&gt;] (clust-id.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-cl</b> [&lt;.xtc/.trr/...&gt;] (clusters.pdb) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-clndx</b> [&lt;.ndx&gt;] (clusters.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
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
<dt><b><b>-[no]dista</b> (no)</b></dt> 
<dd>Use RMSD of distances instead of RMS deviation</dd> 
<dt><b><b>-nlevels</b> &lt;int&gt; (40)</b></dt> 
<dd>Discretize RMSD matrix in this number of levels</dd> 
<dt><b><b>-cutoff</b> &lt;real&gt; (0.1)</b></dt> 
<dd>RMSD cut-off (nm) for two structures to be neighbor</dd> 
<dt><b><b>-[no]fit</b> (yes)</b></dt> 
<dd>Use least squares fitting before RMSD calculation</dd> 
<dt><b><b>-max</b> &lt;real&gt; (-1)</b></dt> 
<dd>Maximum level in RMSD matrix</dd> 
<dt><b><b>-skip</b> &lt;int&gt; (1)</b></dt> 
<dd>Only analyze every nr-th frame</dd> 
<dt><b><b>-[no]av</b> (no)</b></dt> 
<dd>Write average instead of middle structure for each cluster</dd> 
<dt><b><b>-wcl</b> &lt;int&gt; (0)</b></dt> 
<dd>Write the structures for this number of clusters to numbered files</dd> 
<dt><b><b>-nst</b> &lt;int&gt; (1)</b></dt> 
<dd>Only write all structures if more than this number of structures per cluster</dd> 
<dt><b><b>-rmsmin</b> &lt;real&gt; (0)</b></dt> 
<dd>minimum rms difference with rest of cluster for writing structures</dd> 
<dt><b><b>-method</b> &lt;enum&gt; (linkage)</b></dt> 
<dd>Method for cluster determination: linkage, jarvis-patrick, monte-carlo, diagonalization, gromos</dd> 
<dt><b><b>-minstruct</b> &lt;int&gt; (1)</b></dt> 
<dd>Minimum number of structures in cluster for coloring in the <i>.xpm</i> file</dd> 
<dt><b><b>-[no]binary</b> (no)</b></dt> 
<dd>Treat the RMSD matrix as consisting of 0 and 1, where the cut-off is given by <b>-cutoff</b></dd> 
<dt><b><b>-M</b> &lt;int&gt; (10)</b></dt> 
<dd>Number of nearest neighbors considered for Jarvis-Patrick algorithm, 0 is use cutoff</dd> 
<dt><b><b>-P</b> &lt;int&gt; (3)</b></dt> 
<dd>Number of identical nearest neighbors required to form a cluster</dd> 
<dt><b><b>-seed</b> &lt;int&gt; (0)</b></dt> 
<dd>Random number seed for Monte Carlo clustering algorithm (0 means generate)</dd> 
<dt><b><b>-niter</b> &lt;int&gt; (10000)</b></dt> 
<dd>Number of iterations for MC</dd> 
<dt><b><b>-nrandom</b> &lt;int&gt; (0)</b></dt> 
<dd>The first iterations for MC may be done complete random, to shuffle the frames</dd> 
<dt><b><b>-kT</b> &lt;real&gt; (0.001)</b></dt> 
<dd>Boltzmann weighting factor for Monte Carlo optimization (zero turns off uphill steps)</dd> 
<dt><b><b>-[no]pbc</b> (yes)</b></dt> 
<dd>PBC check</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
