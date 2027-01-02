---
title: "cif2cell(1)"
name: "cif2cell"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif2cell/"
description: "cif2cell – prepare CIF files for electronic structure calculations"
---

<p>cif2cell – prepare CIF files for electronic structure calculations</p> <h2>SYNOPSIS</h2>
<pre><code>cif2cell FILE [-p PROGRAM] [other options]</code></pre><h2>DESCRIPTION</h2>
<p>A program for generating input lattice structures to various electronic structure programs from a CIF (Crystallographic Information Framework) file. This code was published in Comput. Phys. Commun. 182, 1183 (2011). Please cite generously.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Print version number.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be as verbose as possible.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress all but explicitly requested screen output. Overrides <b>--verbose</b> flag.</dd>
<dd>General options:</dd></dl>
<dl> 
<dt><b>-f</b> FILE, <b>--file</b>=<i>FILE</i></dt> 
<dd>Input CIF file, unless given as first argument to the program.</dd> 
<dt><b>-p</b> PROGRAM, <b>--program</b>=<i>PROGRAM</i></dt> 
<dd>The electronic structure code you want to create input file(s) for. Currently supports: abinit, ase, atat, bmdl, castep, cellgen, cfg, cif, coo, cp2k, cpmd, crymol, crystal09, elk, emto, exciting, fhi-aims, fleur, hutsepot, kfcd, kgrn, kstr, lammps, mopac, ncol, pwscf, quantum-espresso, rspt, shape, siesta, spacegroup, spc, sprkkr, vasp, xband, xyz. This keyword is case insensitive.</dd> 
<dt><b>-o</b> FILE, <b>--outputfile</b>=<i>FILE</i></dt> 
<dd>Name of output file (if other than default for you electronic structure code).</dd> 
<dt><b>-a</b>, <b>--append</b></dt> 
<dd>Append the output to given output file rather than overwriting.</dd> 
<dt><b>--grammar</b>=<i>GRAMMAR</i></dt> 
<dd>Set the CIF grammar to be used when parsing the input file (default is 1.1).</dd> 
<dt><b>--which-filename</b></dt> 
<dd>If given together with the <b>--program</b> option, the name of the output file will be printed to screen.</dd> 
<dt><b>-b</b> BLOCK, <b>--block</b>=<i>BLOCK</i></dt> 
<dd>Block of data in input file (if there are more than one block in the CIF file).</dd>
<dd>Cell generation options:</dd></dl>
<dl> 
<dt><b>--no-reduce</b></dt> 
<dd>Do not reduce to the primitive cell.</dd> 
<dt><b>--force</b></dt> 
<dd>Attempt to force generation of output file despite problems and/or ambiguities in the input file. There are no guarantees that what you get makes sense, but the program makes an honest attempt. Implies <b>--forcealloy</b>.</dd> 
<dt><b>--force-alloy</b></dt> 
<dd>Force generation of output file for an alloy compound for an electronic structure code that does not implement any alloy theory (such as CPA).</dd> 
<dt><b>--vca</b></dt> 
<dd>Set up an alloy using the virtual crystal approximation (VCA). Currently only supported by the CASTEP interface.</dd> 
<dt><b>--cartesian</b></dt> 
<dd>Make the program generate any output in cartesian coordinates.</dd> 
<dt><b>--coordinate-tolerance</b>=<i>COORDTOL</i></dt> 
<dd>Parameter for determining when two coordinates are the same (default=0.0002).</dd> 
<dt><b>--setup-all</b></dt> 
<dd>Make a more complete setup, not just the geometrical part. This is currently only available for mopac, pwscf, quantum-espresso, rspt, vasp.</dd> 
<dt><b>--k-resolution</b>=<i>KRESOLUTION</i></dt> 
<dd>The desired resolution in k-space (default=0.2). Used for generating k-space grid options if <b>--setup-all</b> is specified.</dd> 
<dt><b>--transform-cell</b>=<i>[[]</i>,[],[]]</dt> 
<dd>Transformation matrix applied to the lattice vectors and the symmetry operations if you, for example, want to realign the cell.</dd> 
<dt><b>--body-centred-setting</b>=<i>0</i>,1</dt> 
<dd>If set to 1, use the more symmetrical set of primitive translation vectors used for the bcc structure also for other body-centred crystals.</dd> 
<dt><b>--cubic-diagonal-z</b></dt> 
<dd>Set up cubic cell with [111] direction along the z-axis.</dd> 
<dt><b>--rhombohedral-diagonal</b></dt> 
<dd>Set up rhombohedral cell with threefold axis along pseudocubic [111] direction.</dd> 
<dt><b>--random-displacements</b>=<i>displacementsize</i></dt> 
<dd>Randomly displace all atoms. Depending on the distribution, the displacement size is either the maximal displacement (for uniform distribution) or the standard deviation (for gaussian distribution) in Angstrom.</dd> 
<dt><b>--random-displacements-distribution</b>=<i>uniform</i>/gaussian</dt> 
<dd>The distribution used for displacing the atoms.</dd> 
<dt><b>--export-cif-labels</b></dt> 
<dd>Export atom labels from the CIF file (currently only supported for castep and RSPt).</dd>
<dd>Supercell generation options:</dd></dl>
<dl> 
<dt><b>--supercell</b>=<i>[k</i>,l,m]/[[],[],[]]</dt> 
<dd>Three integers separated with commas and enclosed in square brackets that specify the dimensions of a supercell OR three vectors of integers that gives the map to the supercell to be constructed from the primitive cell. If combined with the <b>--no-reduce</b> option the supercell will instead be generated based on the conventional cell.</dd> 
<dt><b>--supercell-dimensions</b>=<i>[x</i>,y,z]/[[],[],[]]</dt> 
<dd>Three numbers separated with commas and enclosed in square brackets that specify the desired ABSOLUTE dimensions of a supercell (in angstrom) OR three vectors of numbers that gives the desired lattice vectors. The program will automatically generate a supercell, attempting to get as close as possible to the desired dimensions.</dd> 
<dt><b>--supercell-vacuum</b>=<i>[k</i>,l,m]</dt> 
<dd>Three numbers &gt;=0 separated with commas and enclosed in square brackets that specify a number of unit cell units of vacuum to be added along the first, second or third of the generated lattice vectors.</dd> 
<dt><b>--supercell-translation-vector</b>=<i>[k</i>,l,m], <b>--supercell-prevacuum-translation</b>=<i>[k</i>,l,m]</dt> 
<dd>Three numbers separated with commas and enclosed in square brackets that specify a shift of all atomic positions in the cell prior to vacuum generation (in units of the lattice vectors of the supercell).</dd> 
<dt><b>--supercell-postvacuum-translation</b>=<i>[k</i>,l,m]</dt> 
<dd>Three numbers separated with commas and enclosed in square brackets that specify a final shift of all atomic positions in the final cell (in units of the lattice vectors of the new cell).</dd> 
<dt><b>--supercell-realign</b>=<i>0</i>,1</dt> 
<dd>Realign the supercell lattice vectors with respect to the cartesian reference frame. For orthorhombic cells, it puts the first, second and third lattice vectors along x, y and z, respectively.</dd> 
<dt><b>--supercell-sort</b>=<i>SUPERCELLSORT</i></dt> 
<dd>Sort the atom positions by some scheme. Currently available are: 1) By cartesian coordinate - example: xzy will sort first on x then on z then on y. 2) by lattice vector - example: 132 will sort first by lattice vector 1 then by lattice vector 3 and last by lattice vector 2.</dd>
<dd>Surface generation options:</dd></dl>
<dl> 
<dt><b>--surface-wizard</b>=<i>[h</i>,k,l]</dt> 
<dd>Three integers separated with commas and enclosed in square brackets that specify a (hkl) plane. The wizard will suggest a supercell map that gives the first two lattice vectors in the (hkl) plane. The third lattice vector is selected as the [hkl] direction, or reasonably orthogonal to the (hkl) plane (if the [hkl] direction is far from orthogonal to this plane).</dd>
<dd>Printing options:</dd></dl>
<dl> 
<dt><b>--print-digits</b>=<i>PRINTDIGITS</i></dt> 
<dd>Number of digits used when printing coordinates etc. to screen (default=8). Useful if you need to tweak the screen output for cutting and pasting into some unsupported program. There is no point in going over 16 because of the floating point accuracy.</dd> 
<dt><b>--print-atomic-units</b></dt> 
<dd>Output lattice parameters in bohrradii rather than angstrom.</dd> 
<dt><b>--print-cartesian</b></dt> 
<dd>Atomic sites printed to screen in cartesian rather than lattice coordinates.</dd> 
<dt><b>--print-symmetry-operations</b></dt> 
<dd>Print symmetry operations of the generated cell.</dd> 
<dt><b>--print-seitz-matrices</b></dt> 
<dd>Print symmetry operations of the generated cell in Seitz matrix form.</dd> 
<dt><b>--print-charge-state</b>, <b>--print-oxidation-numbers</b></dt> 
<dd>Print information about the oxidation state from the CIF file.</dd> 
<dt><b>--print-reference-bibtex</b></dt> 
<dd>Print citation in BibTeX format and exit.</dd>
<dd>Program specific options:</dd></dl>
<dl> 
<dt><b>--abinit-braces</b></dt> 
<dd>Put curly braces around input values for ABINIT.</dd> 
<dt><b>--cellgen-map</b>=<i>[[k</i>,l,m],[n,o,p],[q,r,s]]</dt> 
<dd>Nine integers separated with commas and enclosed three and three in square brackets (this is a matrix in Python) that specify the map to a supercell to be output for the RSPt supercell generator 'cellgen'. Overrides <b>--cellgen-supercell-dims</b>.</dd> 
<dt><b>--cellgen-supercell-dimensions</b>=<i>[k</i>,l,m]</dt> 
<dd>Three integers separated with commas and enclosed in square brackets that specify the dimensions of a supercell to be output to the RSPt supercell generator 'cellgen' (the diagonal elements of the 'map').</dd> 
<dt><b>--cellgen-reference-vector</b>=<i>[x</i>,y,z]</dt> 
<dd>Three reals separated with commas and enclosed in square brackets that specify an optional shift of the origin used by the RSPt supercell generator 'cellgen'.</dd> 
<dt><b>--castep-cartesian</b></dt> 
<dd>Output atom positions in cartesian rather than lattice coordinates.</dd> 
<dt><b>--castep-atomic-units</b></dt> 
<dd>Output to CASTEP in atomic units (bohr radii) rather than angstrom.</dd> 
<dt><b>--cpmd-cutoff</b>=<i>CPMDCUTOFF</i></dt> 
<dd>Set the cutoff written to the &amp;SYSTEM block (default=100.0 Ry).</dd> 
<dt><b>--crystal09-rhombohedral-setting</b></dt> 
<dd>For trigonal spacegroups where this is possible, specify the rhombohedral cell in the Crystal09 input.</dd> 
<dt><b>--emto-hard-sphere-radii</b>=<i>HARDSPHERERADII</i></dt> 
<dd>Set hard spheres in KSTR to something other than the default (=0.67).</dd> 
<dt><b>--fhi-aims-cartesian</b></dt> 
<dd>Store the coordinates for FHI-AIMS in cartesian format.</dd> 
<dt><b>--mopac-first-line=</b>&quot;string&quot;</dt> 
<dd>String to be used for the first line (the run commands) of the MOPAC input.</dd> 
<dt><b>--mopac-second-line=</b>&quot;string&quot;</dt> 
<dd>String to be used for the second line (documentation) of the MOPAC input.</dd> 
<dt><b>--mopac-third-line=</b>&quot;string&quot;</dt> 
<dd>String to be used for the third line (documentation) of the MOPAC input.</dd> 
<dt><b>--mopac-freeze-structure</b>=<i>T</i>/F</dt> 
<dd>If set to 'T' then add a 0 after each coordinate (freezing the structure), if set to 'F' then add a 1 (allowing everything to relax).</dd> 
<dt><b>--pwscf-pseudostring</b>=<i>_PSEUDO</i></dt> 
<dd>String to attach to the element name to identify the pseudopotential file (e.g. something like &quot;_HSCV_PBE-1.0.UPF&quot;).</dd> 
<dt><b>--pwscf-atomic-units</b></dt> 
<dd>Write PWSCF .in file in atomic units (bohr) rather than angstrom.</dd> 
<dt><b>--pwscf-alat-units</b></dt> 
<dd>Use 'alat' units for the positions in the PWSCF .in file.</dd> 
<dt><b>--pwscf-cartesian</b></dt> 
<dd>Write lattice vectors and positions to PWSCF .in file in cartesian coordinates and set the lengths scale to 1.</dd> 
<dt><b>--pwscf-cartesian-latticevectors</b></dt> 
<dd>Write lattice vectors to PWSCF .in file in cartesian coordinates and set the lengths scale to 1.</dd> 
<dt><b>--pwscf-cartesian-positions</b></dt> 
<dd>Write lattice positions to PWSCF .in file in cartesian coordinates.</dd> 
<dt><b>--rspt-new</b></dt> 
<dd>Generate a symt.inp file in the new format.</dd> 
<dt><b>--rspt-spinpol</b></dt> 
<dd>Generate new format symt.inp file with spin polarization.</dd> 
<dt><b>--rspt-relativistic</b></dt> 
<dd>Generate new format symt.inp file with relativistic effects.</dd> 
<dt><b>--rspt-spinaxis</b>=<i>[x</i>,y,z]</dt> 
<dd>Spin axis for symt.inp (default is [0.0,0.0,0.0].</dd> 
<dt><b>--rspt-no-spin</b></dt> 
<dd>Force a nonmagnetic setup in conjunction with <b>--setupall</b>.</dd> 
<dt><b>--rspt-mtradii</b>=<i>N</i></dt> 
<dd>Integer that gives the method for setting muffin tin radii.</dd> 
<dt><b>--rspt-cartesian-latticevectors</b></dt> 
<dd>Put lattice vectors in atomic units and the lenght scale parameter to 1.</dd> 
<dt><b>--rspt-pass-wyckoff</b></dt> 
<dd>Pass wyckoff labels from CIF file to the symt/rspt.inp file.</dd> 
<dt><b>--sprkkr-minangmom</b>=<i>SPRKKRMINANGMOM</i></dt> 
<dd>Enforce minimum onsite angular momentum (=l+1, so that 3 will be d-states).</dd> 
<dt><b>--spacegroup-supercell</b>=<i>[k</i>,l,m]</dt> 
<dd>Three integers separated with commas and enclosed in square brackets that specify the dimensions of a supercell to be output to the elk input generator 'spacegroup'.</dd> 
<dt><b>--vasp-format</b>=<i>VASPFORMAT</i></dt> 
<dd>Format of the generated POSCAR file, either 4 or 5. Default is 4.</dd> 
<dt><b>--vasp-print-species</b></dt> 
<dd>Print the atomic species to screen in the order they are put in the POSCAR file (useful for scripting).</dd> 
<dt><b>--vasp-cartesian</b></dt> 
<dd>Write lattice vectors and positions to POSCAR file in cartesian coordinates and set length to 1.</dd> 
<dt><b>--vasp-cartesian-lattice-vectors</b></dt> 
<dd>Write lattice vectors to POSCAR file in cartesian coordinates and set the length scale to 1.</dd> 
<dt><b>--vasp-cartesian-positions</b></dt> 
<dd>Write atomic positions to POSCAR file in Cartesian rather than Direct coordinates.</dd> 
<dt><b>--vasp-selective-dynamics</b></dt> 
<dd>Output POSCAR in selective dynamics format (without any constrained atoms).</dd> 
<dt><b>--vasp-pseudo-libdr</b>=<i>VASPPSEUDOLIB</i></dt> 
<dd>Path to the VASP pseudopotential library. Also settable by the VASP_PAWLIB environment variable.</dd> 
<dt><b>--vasp-pseudo-priority=</b>&quot;_d,_pv,_sv,_h,_s&quot;</dt> 
<dd>Set the priority of different pseudopotentials by a list of suffixes. Also available via the VASP_PP_PRIORITY environment variable.</dd> 
<dt><b>--vasp-encutfac</b>=<i>1</i>.5</dt> 
<dd>Factor that multiplies the maximal ENCUT found in the POTCAR file.</dd> 
<dt><b>--xyz-atomic-units</b></dt> 
<dd>Output xyz file in atomic units (bohr radii) rather than angstrom.</dd>
</dl>
