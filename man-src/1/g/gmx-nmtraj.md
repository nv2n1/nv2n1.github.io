---
title: "gmx-nmtraj(1)"
name: "gmx-nmtraj"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-nmtraj/"
description: "gmx-nmtraj – Generate a virtual oscillating trajectory from an eigenvector"
---

<p>gmx-nmtraj – Generate a virtual oscillating trajectory from an eigenvector</p> <h2>SYNOPSIS</h2>
<pre><code>gmx nmtraj [-s [&lt;.tpr/.gro/...&gt;]] [-v [&lt;.trr/.cpt/...&gt;]]
           [-o [&lt;.xtc/.trr/...&gt;]] [-eignr &lt;string&gt;]
           [-phases &lt;string&gt;] [-temp &lt;real&gt;] [-amplitude &lt;real&gt;]
           [-nframes &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx nmtraj</b> generates an virtual trajectory from an eigenvector, corresponding to a harmonic Cartesian oscillation around the average structure. The eigenvectors should normally be mass-weighted, but you can use non-weighted eigenvectors to generate orthogonal motions. The output frames are written as a trajectory file covering an entire period, and the first frame is the average structure. If you write the trajectory in (or convert to) PDB format you can view it directly in PyMol and also render a photorealistic movie. Motion amplitudes are calculated from the eigenvalues and a preset temperature, assuming equipartition of the energy over all modes. To make the motion clearly visible in PyMol you might want to amplify it by setting an unrealistically high temperature. However, be aware that both the linear Cartesian displacements and mass weighting will lead to serious structure deformation for high amplitudes - this is is simply a limitation of the Cartesian normal mode model. By default the selected eigenvector is set to 7, since the first six normal modes are the translational and rotational degrees of freedom.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-v</b> [&lt;.trr/.cpt/...&gt;] (eigenvec.trr)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xtc/.trr/...&gt;] (nmtraj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-eignr</b> &lt;string&gt; (7)</b></dt> 
<dd>String of eigenvectors to use (first is 1)</dd> 
<dt><b><b>-phases</b> &lt;string&gt; (0.0)</b></dt> 
<dd>String of phases (default is 0.0)</dd> 
<dt><b><b>-temp</b> &lt;real&gt; (300)</b></dt> 
<dd>Temperature (K)</dd> 
<dt><b><b>-amplitude</b> &lt;real&gt; (0.25)</b></dt> 
<dd>Amplitude for modes with eigenvalue&lt;=0</dd> 
<dt><b><b>-nframes</b> &lt;int&gt; (30)</b></dt> 
<dd>Number of frames to generate</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
