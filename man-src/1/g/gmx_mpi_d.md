---
title: "gmx_mpi_d(1)"
name: "gmx_mpi_d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx_mpi_d/"
description: "gmx – molecular dynamics simulation suite"
---

<p>gmx – molecular dynamics simulation suite</p> <h2>SYNOPSIS</h2>
<pre><code>gmx [-[no]h] [-[no]quiet] [-[no]version] [-[no]copyright] [-nice &lt;int&gt;]
    [-[no]backup]</code></pre><h2>DESCRIPTION</h2>
<p>GROMACS is a full-featured suite of programs to perform molecular dynamics simulations, i.e., to simulate the behavior of systems with hundreds to millions of particles using Newtonian equations of motion. It is primarily used for research on proteins, lipids, and polymers, but can be applied to a wide variety of chemical and biological research questions.</p> <h2>OPTIONS</h2>
<p>Other options:</p> <dl> 
<dt><b><b>-[no]h</b> (no)</b></dt> 
<dd>Print help and quit</dd> 
<dt><b><b>-[no]quiet</b> (no)</b></dt> 
<dd>Do not print common startup info or quotes</dd> 
<dt><b><b>-[no]version</b> (no)</b></dt> 
<dd>Print extended version information and quit</dd> 
<dt><b><b>-[no]copyright</b> (no)</b></dt> 
<dd>Print copyright information on startup</dd> 
<dt><b><b>-nice</b> &lt;int&gt; (19)</b></dt> 
<dd>Set the nicelevel (default depends on command)</dd> 
<dt><b><b>-[no]backup</b> (yes)</b></dt> 
<dd>Write backups if output files exist</dd>
</dl><h2>GMX COMMANDS</h2>
<p>The following commands are available. Please refer to their individual man pages or <b>gmx help &lt;command&gt;</b> for further details.</p> <h3>Trajectory analysis</h3> <dl> 
<dt><b><b>gmx-gangle(1)</b></b></dt> 
<dd>Calculate angles</dd> 
<dt><b><b>gmx-convert-trj(1)</b></b></dt> 
<dd>Converts between different trajectory types</dd> 
<dt><b><b>gmx-distance(1)</b></b></dt> 
<dd>Calculate distances between pairs of positions</dd> 
<dt><b><b>gmx-dssp(1)</b></b></dt> 
<dd>Calculate protein secondary structure via DSSP algorithm</dd> 
<dt><b><b>gmx-extract-cluster(1)</b></b></dt> 
<dd>Allows extracting frames corresponding to clusters from trajectory</dd> 
<dt><b><b>gmx-freevolume(1)</b></b></dt> 
<dd>Calculate free volume</dd> 
<dt><b><b>gmx-hbond(1)</b></b></dt> 
<dd>Compute and analyze hydrogen bonds.</dd> 
<dt><b><b>gmx-msd(1)</b></b></dt> 
<dd>Compute mean squared displacements</dd> 
<dt><b><b>gmx-pairdist(1)</b></b></dt> 
<dd>Calculate pairwise distances between groups of positions</dd> 
<dt><b><b>gmx-rdf(1)</b></b></dt> 
<dd>Calculate radial distribution functions</dd> 
<dt><b><b>gmx-sasa(1)</b></b></dt> 
<dd>Compute solvent accessible surface area</dd> 
<dt><b><b>gmx-scattering(1)</b></b></dt> 
<dd>Calculate small angle scattering profiles for SANS or SAXS</dd> 
<dt><b><b>gmx-select(1)</b></b></dt> 
<dd>Print general information about selections</dd> 
<dt><b><b>gmx-trajectory(1)</b></b></dt> 
<dd>Print coordinates, velocities, and/or forces for selections</dd> 
<dt><b><b>gmx-gyrate(1)</b></b></dt> 
<dd>Calculate radius of gyration of a molecule</dd>
</dl><h3>Generating topologies and coordinates</h3> <dl> 
<dt><b><b>gmx-editconf(1)</b></b></dt> 
<dd>Edit the box and write subgroups</dd> 
<dt><b><b>gmx-x2top(1)</b></b></dt> 
<dd>Generate a primitive topology from coordinates</dd> 
<dt><b><b>gmx-solvate(1)</b></b></dt> 
<dd>Solvate a system</dd> 
<dt><b><b>gmx-insert-molecules(1)</b></b></dt> 
<dd>Insert molecules into existing vacancies</dd> 
<dt><b><b>gmx-genconf(1)</b></b></dt> 
<dd>Multiply a conformation in 'random' orientations</dd> 
<dt><b><b>gmx-genion(1)</b></b></dt> 
<dd>Generate monoatomic ions on energetically favorable positions</dd> 
<dt><b><b>gmx-genrestr(1)</b></b></dt> 
<dd>Generate position restraints or distance restraints for index groups</dd> 
<dt><b><b>gmx-pdb2gmx(1)</b></b></dt> 
<dd>Convert coordinate files to topology and FF-compliant coordinate files</dd>
</dl><h3>Running a simulation</h3> <dl> 
<dt><b><b>gmx-grompp(1)</b></b></dt> 
<dd>Make a run input file</dd> 
<dt><b><b>gmx-mdrun(1)</b></b></dt> 
<dd>Perform a simulation, do a normal mode analysis or an energy minimization</dd> 
<dt><b><b>gmx-convert-tpr(1)</b></b></dt> 
<dd>Make a modified run-input file</dd>
</dl><h3>Viewing trajectories</h3> <dl> 
<dt><b><b>gmx-nmtraj(1)</b></b></dt> 
<dd>Generate a virtual oscillating trajectory from an eigenvector</dd>
</dl><h3>Processing energies</h3> <dl> 
<dt><b><b>gmx-enemat(1)</b></b></dt> 
<dd>Extract an energy matrix from an energy file</dd> 
<dt><b><b>gmx-energy(1)</b></b></dt> 
<dd>Writes energies to xvg files and display averages</dd> 
<dt><b><b>gmx-mdrun(1)</b></b></dt> 
<dd>(Re)calculate energies for trajectory frames with -rerun</dd>
</dl><h3>Converting files</h3> <dl> 
<dt><b><b>gmx-editconf(1)</b></b></dt> 
<dd>Convert and manipulates structure files</dd> 
<dt><b><b>gmx-eneconv(1)</b></b></dt> 
<dd>Convert energy files</dd> 
<dt><b><b>gmx-sigeps(1)</b></b></dt> 
<dd>Convert c6/12 or c6/cn combinations to and from sigma/epsilon</dd> 
<dt><b><b>gmx-trjcat(1)</b></b></dt> 
<dd>Concatenate trajectory files</dd> 
<dt><b><b>gmx-trjconv(1)</b></b></dt> 
<dd>Convert and manipulates trajectory files</dd> 
<dt><b><b>gmx-xpm2ps(1)</b></b></dt> 
<dd>Convert XPM (XPixelMap) matrices to postscript or XPM</dd>
</dl><h3>Tools</h3> <dl> 
<dt><b><b>gmx-analyze(1)</b></b></dt> 
<dd>Analyze data sets</dd> 
<dt><b><b>gmx-awh(1)</b></b></dt> 
<dd>Extract data from an accelerated weight histogram (AWH) run</dd> 
<dt><b><b>gmx-filter(1)</b></b></dt> 
<dd>Frequency filter trajectories, useful for making smooth movies</dd> 
<dt><b><b>gmx-lie(1)</b></b></dt> 
<dd>Estimate free energy from linear combinations</dd> 
<dt><b><b>gmx-pme_error(1)</b></b></dt> 
<dd>Estimate the error of using PME with a given input file</dd> 
<dt><b><b>gmx-sham(1)</b></b></dt> 
<dd>Compute free energies or other histograms from histograms</dd> 
<dt><b><b>gmx-spatial(1)</b></b></dt> 
<dd>Calculate the spatial distribution function</dd> 
<dt><b><b>gmx-traj(1)</b></b></dt> 
<dd>Plot x, v, f, box, temperature and rotational energy from trajectories</dd> 
<dt><b><b>gmx-tune_pme(1)</b></b></dt> 
<dd>Time mdrun as a function of PME ranks to optimize settings</dd> 
<dt><b><b>gmx-wham(1)</b></b></dt> 
<dd>Perform weighted histogram analysis after umbrella sampling</dd> 
<dt><b><b>gmx-check(1)</b></b></dt> 
<dd>Check and compare files</dd> 
<dt><b><b>gmx-dump(1)</b></b></dt> 
<dd>Make binary files human readable</dd> 
<dt><b><b>gmx-make_ndx(1)</b></b></dt> 
<dd>Make index files</dd> 
<dt><b><b>gmx-mk_angndx(1)</b></b></dt> 
<dd>Generate index files for 'gmx angle'</dd> 
<dt><b><b>gmx-trjorder(1)</b></b></dt> 
<dd>Order molecules according to their distance to a group</dd> 
<dt><b><b>gmx-xpm2ps(1)</b></b></dt> 
<dd>Convert XPM (XPixelMap) matrices to postscript or XPM</dd> 
<dt><b><b>gmx-report-methods(1)</b></b></dt> 
<dd>Write short summary about the simulation setup to a text file and/or to the standard output.</dd>
</dl><h3>Distances between structures</h3> <dl> 
<dt><b><b>gmx-cluster(1)</b></b></dt> 
<dd>Cluster structures</dd> 
<dt><b><b>gmx-confrms(1)</b></b></dt> 
<dd>Fit two structures and calculates the RMSD</dd> 
<dt><b><b>gmx-rms(1)</b></b></dt> 
<dd>Calculate RMSDs with a reference structure and RMSD matrices</dd> 
<dt><b><b>gmx-rmsf(1)</b></b></dt> 
<dd>Calculate atomic fluctuations</dd>
</dl><h3>Distances in structures over time</h3> <dl> 
<dt><b><b>gmx-mindist(1)</b></b></dt> 
<dd>Calculate the minimum distance between two groups</dd> 
<dt><b><b>gmx-mdmat(1)</b></b></dt> 
<dd>Calculate residue contact maps</dd> 
<dt><b><b>gmx-polystat(1)</b></b></dt> 
<dd>Calculate static properties of polymers</dd> 
<dt><b><b>gmx-rmsdist(1)</b></b></dt> 
<dd>Calculate atom pair distances averaged with power -2, -3 or -6</dd>
</dl><h3>Mass distribution properties over time</h3> <dl> 
<dt><b><b>gmx-gyrate-legacy(1)</b></b></dt> 
<dd>Calculate the radius of gyration</dd> 
<dt><b><b>gmx-polystat(1)</b></b></dt> 
<dd>Calculate static properties of polymers</dd> 
<dt><b><b>gmx-rdf(1)</b></b></dt> 
<dd>Calculate radial distribution functions</dd> 
<dt><b><b>gmx-rotacf(1)</b></b></dt> 
<dd>Calculate the rotational correlation function for molecules</dd> 
<dt><b><b>gmx-rotmat(1)</b></b></dt> 
<dd>Plot the rotation matrix for fitting to a reference structure</dd> 
<dt><b><b>gmx-sans-legacy(1)</b></b></dt> 
<dd>Compute small angle neutron scattering spectra</dd> 
<dt><b><b>gmx-saxs-legacy(1)</b></b></dt> 
<dd>Compute small angle X-ray scattering spectra</dd> 
<dt><b><b>gmx-traj(1)</b></b></dt> 
<dd>Plot x, v, f, box, temperature and rotational energy from trajectories</dd> 
<dt><b><b>gmx-vanhove(1)</b></b></dt> 
<dd>Compute Van Hove displacement and correlation functions</dd>
</dl><h3>Analyzing bonded interactions</h3> <dl> 
<dt><b><b>gmx-angle(1)</b></b></dt> 
<dd>Calculate distributions and correlations for angles and dihedrals</dd> 
<dt><b><b>gmx-mk_angndx(1)</b></b></dt> 
<dd>Generate index files for 'gmx angle'</dd>
</dl><h3>Structural properties</h3> <dl> 
<dt><b><b>gmx-bundle(1)</b></b></dt> 
<dd>Analyze bundles of axes, e.g., helices</dd> 
<dt><b><b>gmx-clustsize(1)</b></b></dt> 
<dd>Calculate size distributions of atomic clusters</dd> 
<dt><b><b>gmx-disre(1)</b></b></dt> 
<dd>Analyze distance restraints</dd> 
<dt><b><b>gmx-hbond-legacy(1)</b></b></dt> 
<dd>Compute and analyze hydrogen bonds</dd> 
<dt><b><b>gmx-order(1)</b></b></dt> 
<dd>Compute the order parameter per atom for carbon tails</dd> 
<dt><b><b>gmx-principal(1)</b></b></dt> 
<dd>Calculate principal axes of inertia for a group of atoms</dd> 
<dt><b><b>gmx-rdf(1)</b></b></dt> 
<dd>Calculate radial distribution functions</dd> 
<dt><b><b>gmx-saltbr(1)</b></b></dt> 
<dd>Compute salt bridges</dd> 
<dt><b><b>gmx-sorient(1)</b></b></dt> 
<dd>Analyze solvent orientation around solutes</dd> 
<dt><b><b>gmx-spol(1)</b></b></dt> 
<dd>Analyze solvent dipole orientation and polarization around solutes</dd>
</dl><h3>Kinetic properties</h3> <dl> 
<dt><b><b>gmx-bar(1)</b></b></dt> 
<dd>Calculate free energy difference estimates through Bennett's acceptance ratio</dd> 
<dt><b><b>gmx-current(1)</b></b></dt> 
<dd>Calculate dielectric constants and current autocorrelation function</dd> 
<dt><b><b>gmx-dos(1)</b></b></dt> 
<dd>Analyze density of states and properties based on that</dd> 
<dt><b><b>gmx-dyecoupl(1)</b></b></dt> 
<dd>Extract dye dynamics from trajectories</dd> 
<dt><b><b>gmx-principal(1)</b></b></dt> 
<dd>Calculate principal axes of inertia for a group of atoms</dd> 
<dt><b><b>gmx-tcaf(1)</b></b></dt> 
<dd>Calculate viscosities of liquids</dd> 
<dt><b><b>gmx-traj(1)</b></b></dt> 
<dd>Plot x, v, f, box, temperature and rotational energy from trajectories</dd> 
<dt><b><b>gmx-vanhove(1)</b></b></dt> 
<dd>Compute Van Hove displacement and correlation functions</dd> 
<dt><b><b>gmx-velacc(1)</b></b></dt> 
<dd>Calculate velocity autocorrelation functions</dd>
</dl><h3>Electrostatic properties</h3> <dl> 
<dt><b><b>gmx-current(1)</b></b></dt> 
<dd>Calculate dielectric constants and current autocorrelation function</dd> 
<dt><b><b>gmx-dielectric(1)</b></b></dt> 
<dd>Calculate frequency dependent dielectric constants</dd> 
<dt><b><b>gmx-dipoles(1)</b></b></dt> 
<dd>Compute the total dipole plus fluctuations</dd> 
<dt><b><b>gmx-potential(1)</b></b></dt> 
<dd>Calculate the electrostatic potential across the box</dd> 
<dt><b><b>gmx-spol(1)</b></b></dt> 
<dd>Analyze solvent dipole orientation and polarization around solutes</dd> 
<dt><b><b>gmx-genion(1)</b></b></dt> 
<dd>Generate monoatomic ions on energetically favorable positions</dd>
</dl><h3>Protein-specific analysis</h3> <dl> 
<dt><b><b>gmx-chi(1)</b></b></dt> 
<dd>Calculate everything you want to know about chi and other dihedrals</dd> 
<dt><b><b>gmx-helix(1)</b></b></dt> 
<dd>Calculate basic properties of alpha helices</dd> 
<dt><b><b>gmx-helixorient(1)</b></b></dt> 
<dd>Calculate local pitch/bending/rotation/orientation inside helices</dd> 
<dt><b><b>gmx-rama(1)</b></b></dt> 
<dd>Compute Ramachandran plots</dd> 
<dt><b><b>gmx-wheel(1)</b></b></dt> 
<dd>Plot helical wheels</dd>
</dl><h3>Interfaces</h3> <dl> 
<dt><b><b>gmx-bundle(1)</b></b></dt> 
<dd>Analyze bundles of axes, e.g., helices</dd> 
<dt><b><b>gmx-density(1)</b></b></dt> 
<dd>Calculate the density of the system</dd> 
<dt><b><b>gmx-densmap(1)</b></b></dt> 
<dd>Calculate 2D planar or axial-radial density maps</dd> 
<dt><b><b>gmx-densorder(1)</b></b></dt> 
<dd>Calculate surface fluctuations</dd> 
<dt><b><b>gmx-h2order(1)</b></b></dt> 
<dd>Compute the orientation of water molecules</dd> 
<dt><b><b>gmx-hydorder(1)</b></b></dt> 
<dd>Compute tetrahedrality parameters around a given atom</dd> 
<dt><b><b>gmx-order(1)</b></b></dt> 
<dd>Compute the order parameter per atom for carbon tails</dd> 
<dt><b><b>gmx-potential(1)</b></b></dt> 
<dd>Calculate the electrostatic potential across the box</dd>
</dl><h3>Covariance analysis</h3> <dl> 
<dt><b><b>gmx-anaeig(1)</b></b></dt> 
<dd>Analyze the eigenvectors</dd> 
<dt><b><b>gmx-covar(1)</b></b></dt> 
<dd>Calculate and diagonalize the covariance matrix</dd> 
<dt><b><b>gmx-make_edi(1)</b></b></dt> 
<dd>Generate input files for essential dynamics sampling</dd>
</dl><h3>Normal modes</h3> <dl> 
<dt><b><b>gmx-anaeig(1)</b></b></dt> 
<dd>Analyze the normal modes</dd> 
<dt><b><b>gmx-nmeig(1)</b></b></dt> 
<dd>Diagonalize the Hessian for normal mode analysis</dd> 
<dt><b><b>gmx-nmtraj(1)</b></b></dt> 
<dd>Generate a virtual oscillating trajectory from an eigenvector</dd> 
<dt><b><b>gmx-nmens(1)</b></b></dt> 
<dd>Generate an ensemble of structures from the normal modes</dd> 
<dt><b><b>gmx-grompp(1)</b></b></dt> 
<dd>Make a run input file</dd> 
<dt><b><b>gmx-mdrun(1)</b></b></dt> 
<dd>Find a potential energy minimum and calculate the Hessian</dd>
</dl><h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
