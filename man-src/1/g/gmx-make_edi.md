---
title: "gmx-make_edi(1)"
name: "gmx-make_edi"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-make_edi/"
description: "gmx-make_edi – Generate input files for essential dynamics sampling"
---

<p>gmx-make_edi – Generate input files for essential dynamics sampling</p> <h2>SYNOPSIS</h2>
<pre><code>gmx make_edi [-f [&lt;.trr/.cpt/...&gt;]] [-eig [&lt;.xvg&gt;]]
             [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
             [-tar [&lt;.gro/.g96/...&gt;]] [-ori [&lt;.gro/.g96/...&gt;]]
             [-o [&lt;.edi&gt;]] [-xvg &lt;enum&gt;] [-mon &lt;string&gt;]
             [-linfix &lt;string&gt;] [-linacc &lt;string&gt;] [-radfix &lt;string&gt;]
             [-radacc &lt;string&gt;] [-radcon &lt;string&gt;] [-flood &lt;string&gt;]
             [-outfrq &lt;int&gt;] [-slope &lt;real&gt;] [-linstep &lt;string&gt;]
             [-accdir &lt;string&gt;] [-radstep &lt;real&gt;] [-maxedsteps &lt;int&gt;]
             [-eqsteps &lt;int&gt;] [-deltaF0 &lt;real&gt;] [-deltaF &lt;real&gt;]
             [-tau &lt;real&gt;] [-Eflnull &lt;real&gt;] [-T &lt;real&gt;]
             [-alpha &lt;real&gt;] [-[no]restrain] [-[no]hessian]
             [-[no]harmonic] [-constF &lt;string&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx make_edi</b> generates an essential dynamics (ED) sampling input file to be used with <b>mdrun</b> based on eigenvectors of a covariance matrix (<i>gmx covar</i>) or from a normal modes analysis (<i>gmx nmeig</i>). ED sampling can be used to manipulate the position along collective coordinates (eigenvectors) of (biological) macromolecules during a simulation. Particularly, it may be used to enhance the sampling efficiency of MD simulations by stimulating the system to explore new regions along these collective coordinates. A number of different algorithms are implemented to drive the system along the eigenvectors (<b>-linfix</b>, <b>-linacc</b>, <b>-radfix</b>, <b>-radacc</b>, <b>-radcon</b>), to keep the position along a certain (set of) coordinate(s) fixed (<b>-linfix</b>), or to only monitor the projections of the positions onto these coordinates (<b>-mon</b>).</p>
<p>References:</p>
<p>A. Amadei, A.B.M. Linssen, B.L. de Groot, D.M.F. van Aalten and H.J.C. Berendsen; An efficient method for sampling the essential subspace of proteins., J. Biomol. Struct. Dyn. 13:615-626 (1996)</p>
<p>B.L. de Groot, A. Amadei, D.M.F. van Aalten and H.J.C. Berendsen; Towards an exhaustive sampling of the configurational spaces of the two forms of the peptide hormone guanylin, J. Biomol. Struct. Dyn. 13 : 741-751 (1996)</p>
<p>B.L. de Groot, A.Amadei, R.M. Scheek, N.A.J. van Nuland and H.J.C. Berendsen; An extended sampling of the configurational space of HPr from E. coli Proteins: Struct. Funct. Gen. 26: 314-322 (1996)</p>
<p>You will be prompted for one or more index groups that correspond to the eigenvectors, reference structure, target positions, etc.</p>
<p><b>-mon</b>: monitor projections of the coordinates onto selected eigenvectors.</p>
<p><b>-linfix</b>: perform fixed-step linear expansion along selected eigenvectors.</p>
<p><b>-linacc</b>: perform acceptance linear expansion along selected eigenvectors. (steps in the desired directions will be accepted, others will be rejected).</p>
<p><b>-radfix</b>: perform fixed-step radius expansion along selected eigenvectors.</p>
<p><b>-radacc</b>: perform acceptance radius expansion along selected eigenvectors. (steps in the desired direction will be accepted, others will be rejected). <b>Note:</b> by default the starting MD structure will be taken as origin of the first expansion cycle for radius expansion. If <b>-ori</b> is specified, you will be able to read in a structure file that defines an external origin.</p>
<p><b>-radcon</b>: perform acceptance radius contraction along selected eigenvectors towards a target structure specified with <b>-tar</b>.</p>
<p>NOTE: each eigenvector can be selected only once.</p>
<p><b>-outfrq</b>: frequency (in steps) of writing out projections etc. to <i>.xvg</i> file</p>
<p><b>-slope</b>: minimal slope in acceptance radius expansion. A new expansion cycle will be started if the spontaneous increase of the radius (in nm/step) is less than the value specified.</p>
<p><b>-maxedsteps</b>: maximum number of steps per cycle in radius expansion before a new cycle is started.</p>
<p>Note on the parallel implementation: since ED sampling is a 'global' thing (collective coordinates etc.), at least on the 'protein' side, ED sampling is not very parallel-friendly from an implementation point of view. Because parallel ED requires some extra communication, expect the performance to be lower as in a free MD simulation, especially on a large number of ranks and/or when the ED group contains a lot of atoms.</p>
<p>Please also note that if your ED group contains more than a single protein, then the <i>.tpr</i> file must contain the correct PBC representation of the ED group. Take a look on the initial RMSD from the reference structure, which is printed out at the start of the simulation; if this is much higher than expected, one of the ED molecules might be shifted by a box vector.</p>
<p>All ED-related output of <b>mdrun</b> (specify with <b>-eo</b>) is written to a <i>.xvg</i> file as a function of time in intervals of OUTFRQ steps.</p>
<p><b>Note</b> that you can impose multiple ED constraints and flooding potentials in a single simulation (on different molecules) if several <i>.edi</i> files were concatenated first. The constraints are applied in the order they appear in the <i>.edi</i> file. Depending on what was specified in the <i>.edi</i> input file, the output file contains for each ED dataset</p> <ul> <li>the RMSD of the fitted molecule to the reference structure (for atoms involved in fitting prior to calculating the ED constraints)</li> <li>projections of the positions onto selected eigenvectors</li>
</ul>
<p>FLOODING:</p>
<p>with <b>-flood</b>, you can specify which eigenvectors are used to compute a flooding potential, which will lead to extra forces expelling the structure out of the region described by the covariance matrix. If you switch -restrain the potential is inverted and the structure is kept in that region.</p>
<p>The origin is normally the average structure stored in the <b>eigvec.trr</b> file. It can be changed with <b>-ori</b> to an arbitrary position in configuration space. With <b>-tau</b>, <b>-deltaF0</b>, and <b>-Eflnull</b> you control the flooding behaviour. Efl is the flooding strength, it is updated according to the rule of adaptive flooding. Tau is the time constant of adaptive flooding, high tau means slow adaption (i.e. growth). DeltaF0 is the flooding strength you want to reach after tau ps of simulation. To use constant Efl set <b>-tau</b> to zero.</p>
<p><b>-alpha</b> is a fudge parameter to control the width of the flooding potential. A value of 2 has been found to give good results for most standard cases in flooding of proteins. alpha basically accounts for incomplete sampling, if you sampled further the width of the ensemble would increase, this is mimicked by alpha &gt; 1. For restraining, alpha &lt; 1 can give you smaller width in the restraining potential.</p>
<p>RESTART and FLOODING: If you want to restart a crashed flooding simulation please find the values deltaF and Efl in the output file and manually put them into the <i>.edi</i> file under DELTA_F0 and EFL_NULL.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.trr/.cpt/...&gt;] (eigenvec.trr)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd> 
<dt><b><b>-eig</b> [&lt;.xvg&gt;] (eigenval.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-tar</b> [&lt;.gro/.g96/...&gt;] (target.gro) (Optional)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd> 
<dt><b><b>-ori</b> [&lt;.gro/.g96/...&gt;] (origin.gro) (Optional)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.edi&gt;] (sam.edi)</b></dt> 
<dd>ED sampling input</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-mon</b> &lt;string&gt;</b></dt> 
<dd>Indices of eigenvectors for projections of x (e.g. 1,2-5,9) or 1-100:10 means 1 11 21 31 ... 91</dd> 
<dt><b><b>-linfix</b> &lt;string&gt;</b></dt> 
<dd>Indices of eigenvectors for fixed increment linear sampling</dd> 
<dt><b><b>-linacc</b> &lt;string&gt;</b></dt> 
<dd>Indices of eigenvectors for acceptance linear sampling</dd> 
<dt><b><b>-radfix</b> &lt;string&gt;</b></dt> 
<dd>Indices of eigenvectors for fixed increment radius expansion</dd> 
<dt><b><b>-radacc</b> &lt;string&gt;</b></dt> 
<dd>Indices of eigenvectors for acceptance radius expansion</dd> 
<dt><b><b>-radcon</b> &lt;string&gt;</b></dt> 
<dd>Indices of eigenvectors for acceptance radius contraction</dd> 
<dt><b><b>-flood</b> &lt;string&gt;</b></dt> 
<dd>Indices of eigenvectors for flooding</dd> 
<dt><b><b>-outfrq</b> &lt;int&gt; (100)</b></dt> 
<dd>Frequency (in steps) of writing output in <i>.xvg</i> file</dd> 
<dt><b><b>-slope</b> &lt;real&gt; (0)</b></dt> 
<dd>Minimal slope in acceptance radius expansion</dd> 
<dt><b><b>-linstep</b> &lt;string&gt;</b></dt> 
<dd>Stepsizes (nm/step) for fixed increment linear sampling (put in quotes! &quot;1.0 2.3 5.1 -3.1&quot;)</dd> 
<dt><b><b>-accdir</b> &lt;string&gt;</b></dt> 
<dd>Directions for acceptance linear sampling - only sign counts! (put in quotes! &quot;-1 +1 -1.1&quot;)</dd> 
<dt><b><b>-radstep</b> &lt;real&gt; (0)</b></dt> 
<dd>Stepsize (nm/step) for fixed increment radius expansion</dd> 
<dt><b><b>-maxedsteps</b> &lt;int&gt; (0)</b></dt> 
<dd>Maximum number of steps per cycle</dd> 
<dt><b><b>-eqsteps</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of steps to run without any perturbations</dd> 
<dt><b><b>-deltaF0</b> &lt;real&gt; (150)</b></dt> 
<dd>Target destabilization energy for flooding</dd> 
<dt><b><b>-deltaF</b> &lt;real&gt; (0)</b></dt> 
<dd>Start deltaF with this parameter - default 0, nonzero values only needed for restart</dd> 
<dt><b><b>-tau</b> &lt;real&gt; (0.1)</b></dt> 
<dd>Coupling constant for adaption of flooding strength according to deltaF0, 0 = infinity i.e. constant flooding strength</dd> 
<dt><b><b>-Eflnull</b> &lt;real&gt; (0)</b></dt> 
<dd>The starting value of the flooding strength. The flooding strength is updated according to the adaptive flooding scheme. For a constant flooding strength use <b>-tau</b> 0.</dd> 
<dt><b><b>-T</b> &lt;real&gt; (300)</b></dt> 
<dd>T is temperature, the value is needed if you want to do flooding</dd> 
<dt><b><b>-alpha</b> &lt;real&gt; (1)</b></dt> 
<dd>Scale width of gaussian flooding potential with alpha^2</dd> 
<dt><b><b>-[no]restrain</b> (no)</b></dt> 
<dd>Use the flooding potential with inverted sign -&gt; effects as quasiharmonic restraining potential</dd> 
<dt><b><b>-[no]hessian</b> (no)</b></dt> 
<dd>The eigenvectors and eigenvalues are from a Hessian matrix</dd> 
<dt><b><b>-[no]harmonic</b> (no)</b></dt> 
<dd>The eigenvalues are interpreted as spring constant</dd> 
<dt><b><b>-constF</b> &lt;string&gt;</b></dt> 
<dd>Constant force flooding: manually set the forces for the eigenvectors selected with -flood (put in quotes! &quot;1.0 2.3 5.1 -3.1&quot;). No other flooding parameters are needed when specifying the forces directly.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
