---
title: "phonopy(1)"
name: "phonopy"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phonopy/"
description: "phonopy – manual page for phonopy 2.48.0"
---

<p>phonopy – manual page for phonopy 2.48.0</p> <h2>DESCRIPTION</h2>
<p>usage: phonopy [-h] [--abacus] [--abinit] [--aims] [--castep] [--cp2k]</p>
<dl> 
 
<dd>[--crystal] [--dftb+] [--elk] [--fleur] [--lammps] [--qlm] [--qe] [--siesta] [--turbomole] [--vasp] [--wien2k] [--pwmat] [--alm] [--amplitude DISPLACEMENT_DISTANCE] [--amax DISPLACEMENT_DISTANCE_MAX] [--anime ANIME [ANIME ...]] [--band BAND_PATHS [BAND_PATHS ...]] [--band-connection] [--band-const-interval] [--band-labels BAND_LABELS [BAND_LABELS ...]] [--band-format BAND_FORMAT] [--band-points BAND_POINTS] [--bi BAND_INDICES [BAND_INDICES ...]] [-c FILE] [--classical] [--cutoff-freq CUTOFF_FREQUENCY] [--cutoff-radius CUTOFF_RADIUS] [-d] [--dim SUPERCELL_DIMENSION [SUPERCELL_DIMENSION ...]] [--dm-decimals DYNAMICAL_MATRIX_DECIMALS] [--dos] [--eigvecs] [-f CREATE_FORCE_SETS [CREATE_FORCE_SETS ...]] [--factor FREQUENCY_CONVERSION_FACTOR] [--fc FILE] [--fc-calc FC_CALCULATOR] [--fc-calc-opt FC_CALCULATOR_OPTIONS] [--fc-decimals FORCE_CONSTANTS_DECIMALS] [--fc-format FC_FORMAT] [--fc-spg-symmetry] [--fc-symmetry] [--fits-debye-model] [--full-fc] [--fz CREATE_FORCE_SETS_ZERO [CREATE_FORCE_SETS_ZERO ...]] [--fmax FMAX] [--fmin FMIN] [--fpitch FPITCH] [--gc] [--gv] [--gv-delta-q GV_DELTA_Q] [--hdf5] [--hdf5-compression HDF5_COMPRESSION] [--irreps IRREPS_QPOINT [IRREPS_QPOINT ...]] [--include-fc] [--include-fs] [--include-disp] [--include-all] [--legend] [--legacy-plot] [--lcg] [--loglevel LOGLEVEL] [--mass MASSES [MASSES ...]] [--mass-ase-iupac2016] [--magmom MAGMOMS [MAGMOMS ...]] [--mesh-format MESH_FORMAT] [--modulation MODULATION [MODULATION ...]] [--mp MESH_NUMBERS [MESH_NUMBERS ...]] [--mlp-params MLP_PARAMS] [--moment] [--moment-order MOMENT_ORDER] [--nac] [--nac-method NAC_METHOD] [--nodiag] [--nomeshsym] [--nosym] [--nowritemesh] [-p] [--pa PRIMITIVE_AXES [PRIMITIVE_AXES ...]] [--pd PROJECTION_DIRECTION [PROJECTION_DIRECTION ...]] [--pdos PDOS [PDOS ...]] [--pm] [--pr] [--pt] [--pypolymlp] [--qpoints QPOINTS [QPOINTS ...]] [--qpoints-format QPOINTS_FORMAT] [--q-direction NAC_Q_DIRECTION [NAC_Q_DIRECTION ...]] [-q] [--random-seed RANDOM_SEED] [--rd RANDOM_DISPLACEMENTS] [--rd-auto-factor RD_NUMBER_ESTIMATION_FACTOR] [--rd-temperature TEMPERATURE] [--readfc] [--readfc-format READFC_FORMAT] [--read-qpoints] [--relax-atomic-positions] [-s] [--sp] [--show-irreps] [--sigma SIGMA] [--sscha SSCHA_ITERATIONS] [--symfc] [--symmetry] [-t] [--td] [--tdm] [--tdm-cif TEMPERATURE] [--temperature TEMPERATURE] [--tmax TMAX] [--tmin TMIN] [--tolerance SYMMETRY_TOLERANCE] [--trigonal] [--tstep TSTEP] [-v] [--wien2k-p1] [--writefc] [--writefc-format WRITEFC_FORMAT] [--writedm] [--xyz-projection] [filename ...]</dd>
</dl>
<p>Phonopy command-line-tool</p> <h3>positional arguments:</h3>
<dl> 
<dt>filename</dt> 
<dd>Phonopy configure file. However if the file is recognized as phonopy.yaml like file, this file is read as phonopy.yaml like file.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--abacus</b></dt> 
<dd>Invoke ABACUS mode</dd> 
<dt><b>--abinit</b></dt> 
<dd>Invoke Abinit mode</dd> 
<dt><b>--aims</b></dt> 
<dd>Invoke FHI-aims mode</dd> 
<dt><b>--castep</b></dt> 
<dd>Invoke CASTEP mode</dd> 
<dt><b>--cp2k</b></dt> 
<dd>Invoke CP2K mode</dd> 
<dt><b>--crystal</b></dt> 
<dd>Invoke CRYSTAL mode</dd> 
<dt><b>--dftb</b>+</dt> 
<dd>Invoke dftb+ mode</dd> 
<dt><b>--elk</b></dt> 
<dd>Invoke elk mode</dd> 
<dt><b>--fleur</b></dt> 
<dd>Invoke Fleur mode</dd> 
<dt><b>--lammps</b></dt> 
<dd>Invoke Lammps mode</dd> 
<dt><b>--qlm</b></dt> 
<dd>Invoke Questaal/LMTO mode</dd> 
<dt><b>--qe</b></dt> 
<dd>Invoke Quantum espresso (QE) mode</dd> 
<dt><b>--siesta</b></dt> 
<dd>Invoke Siesta mode</dd> 
<dt><b>--turbomole</b></dt> 
<dd>Invoke TURBOMOLE mode</dd> 
<dt><b>--vasp</b></dt> 
<dd>Invoke Vasp mode</dd> 
<dt><b>--wien2k</b></dt> 
<dd>Invoke Wien2k mode</dd> 
<dt><b>--pwmat</b></dt> 
<dd>Invoke PWmat mode</dd> 
<dt><b>--alm</b></dt> 
<dd>Use ALM for generating force constants</dd> 
<dt><b>--amplitude</b>, <b>--amin</b> DISPLACEMENT_DISTANCE</dt> 
<dd>Distance of displacements and also minimum distance of displacements in random displacements</dd> 
<dt><b>--amax</b> DISPLACEMENT_DISTANCE_MAX</dt> 
<dd>Minimum distance of displacements in random displacements</dd> 
<dt><b>--anime</b> ANIME [ANIME ...]</dt> 
<dd>Same as ANIME tag</dd> 
<dt><b>--band</b> BAND_PATHS [BAND_PATHS ...]</dt> 
<dd>Same behavior as BAND tag</dd> 
<dt><b>--band-connection</b></dt> 
<dd>Treat band crossings</dd> 
<dt><b>--band-const-interval</b></dt> 
<dd>Band paths are sampled with similar interval.</dd> 
<dt><b>--band-labels</b> BAND_LABELS [BAND_LABELS ...]</dt> 
<dd>Show labels at band segments</dd> 
<dt><b>--band-format</b> BAND_FORMAT</dt> 
<dd>Band structure output file-format</dd> 
<dt><b>--band-points</b> BAND_POINTS</dt> 
<dd>Number of points calculated on a band segment in the band structure mode</dd> 
<dt><b>--bi</b>, <b>--band-indices</b> BAND_INDICES [BAND_INDICES ...]</dt> 
<dd>Band indices to be included to calcualte thermal properties</dd> 
<dt><b>-c</b>, <b>--cell</b> FILE</dt> 
<dd>Read unit cell</dd> 
<dt><b>--classical</b></dt> 
<dd>Compute thermodynamic properties using classical statistics.</dd> 
<dt><b>--cutoff-freq</b>, <b>--cutoff-frequency</b> CUTOFF_FREQUENCY</dt> 
<dd>Thermal properties are not calculated below this cutoff frequency.</dd> 
<dt><b>--cutoff-radius</b> CUTOFF_RADIUS</dt> 
<dd>Out of cutoff radius, force constants are set zero.</dd> 
<dt><b>-d</b>, <b>--displacement</b></dt> 
<dd>Create supercells with displacements</dd> 
<dt><b>--dim</b> SUPERCELL_DIMENSION [SUPERCELL_DIMENSION ...]</dt> 
<dd>Same behavior as DIM tag</dd> 
<dt><b>--dm-decimals</b> DYNAMICAL_MATRIX_DECIMALS</dt> 
<dd>Decimals of values of decimals</dd> 
<dt><b>--dos</b></dt> 
<dd>Calculate (P)DOS</dd> 
<dt><b>--eigvecs</b>, <b>--eigenvectors</b></dt> 
<dd>Output eigenvectors</dd> 
<dt><b>-f</b>, <b>--force-sets</b> CREATE_FORCE_SETS [CREATE_FORCE_SETS ...]</dt> 
<dd>Create FORCE_SETS</dd> 
<dt><b>--factor</b> FREQUENCY_CONVERSION_FACTOR</dt> 
<dd>Frequency unit conversion factor</dd> 
<dt><b>--fc</b>, <b>--force-constants</b> FILE</dt> 
<dd>Create FORCE_CONSTANTS from vaspurn.xml. vasprun.xml has to be passed as argument.</dd> 
<dt><b>--fc-calc</b>, <b>--fc-calculator</b> FC_CALCULATOR</dt> 
<dd>Force constants calculator</dd> 
<dt><b>--fc-calc-opt</b>, <b>--fc-calculator-options</b> FC_CALCULATOR_OPTIONS</dt> 
<dd>Options for force constants calculator as comma separated string with the style of key = values</dd> 
<dt><b>--fc-decimals</b> FORCE_CONSTANTS_DECIMALS</dt> 
<dd>Decimals of values of force constants</dd> 
<dt><b>--fc-format</b> FC_FORMAT</dt> 
<dd>Force constants input/output file-format</dd> 
<dt><b>--fc-spg-symmetry</b></dt> 
<dd>Enforce space group symmetry to force constants</dd> 
<dt><b>--fc-symmetry</b>, <b>--sym-fc</b></dt> 
<dd>Symmetrize force constants</dd> 
<dt><b>--fits-debye-model</b></dt> 
<dd>Fits total DOS to a Debye model</dd> 
<dt><b>--full-fc</b></dt> 
<dd>Calculate full supercell force constants matrix</dd> 
<dt><b>--fz</b>, <b>--force-sets-zero</b> CREATE_FORCE_SETS_ZERO [CREATE_FORCE_SETS_ZERO ...]</dt> 
<dd>Create FORCE_SETS. disp.yaml in the current directory and vapsrun.xml's for VASP or case.scf(m) for Wien2k as arguments are required. The first argument is that of the perfect supercell to subtract residual forces</dd> 
<dt><b>--fmax</b> FMAX</dt> 
<dd>Maximum frequency used for DOS or moment calculation</dd> 
<dt><b>--fmin</b> FMIN</dt> 
<dd>Minimum frequency used for DOS or moment calculation</dd> 
<dt><b>--fpitch</b> FPITCH</dt> 
<dd>Frequency pitch used for DOS or moment calculation</dd> 
<dt><b>--gc</b>, <b>--gamma-center</b></dt> 
<dd>Set mesh as Gamma center</dd> 
<dt><b>--gv</b>, <b>--group-velocity</b></dt> 
<dd>Calculate group velocities at q-points</dd> 
<dt><b>--gv-delta-q</b> GV_DELTA_Q</dt> 
<dd>Delta-q distance used for group velocity calculation</dd> 
<dt><b>--hdf5</b></dt> 
<dd>Use hdf5 for force constants</dd> 
<dt><b>--hdf5-compression</b> HDF5_COMPRESSION</dt> 
<dd>hdf5 compression filter (default: &quot;gzip&quot;) and &quot;none&quot; for no compression</dd> 
<dt><b>--irreps</b>, <b>--irreps-qpoint</b> IRREPS_QPOINT [IRREPS_QPOINT ...]</dt> 
<dd>A q-point where characters of irreps are calculated</dd> 
<dt><b>--include-fc</b></dt> 
<dd>Include force constants in phonopy.yaml</dd> 
<dt><b>--include-fs</b></dt> 
<dd>Include force sets in phonopy.yaml</dd> 
<dt><b>--include-disp</b></dt> 
<dd>Include displacements in phonopy.yaml</dd> 
<dt><b>--include-all</b></dt> 
<dd>Include all output file data in phonopy.yaml</dd> 
<dt><b>--legend</b></dt> 
<dd>Legend of plots is shown in thermal displacements</dd> 
<dt><b>--legacy-plot</b></dt> 
<dd>Legacy style band structure pl</dd> 
<dt><b>--lcg</b>, <b>--little-cogroup</b></dt> 
<dd>Show irreps of little co-group (or point-group of wave vector q) instead of little group</dd> 
<dt><b>--loglevel</b> LOGLEVEL</dt> 
<dd>Log level</dd> 
<dt><b>--mass</b> MASSES [MASSES ...]</dt> 
<dd>Same as MASS tag</dd> 
<dt><b>--mass-ase-iupac2016</b></dt> 
<dd>Import atomic weights from ASE according to IUPAC 2016</dd> 
<dt><b>--magmom</b> MAGMOMS [MAGMOMS ...]</dt> 
<dd>Same as MAGMOM tag</dd> 
<dt><b>--mesh-format</b> MESH_FORMAT</dt> 
<dd>Mesh output file-format</dd> 
<dt><b>--modulation</b> MODULATION [MODULATION ...]</dt> 
<dd>Same as MODULATION tag</dd> 
<dt><b>--mp</b>, <b>--mesh</b> MESH_NUMBERS [MESH_NUMBERS ...]</dt> 
<dd>Same behavior as MP tag</dd> 
<dt><b>--mlp-params</b> MLP_PARAMS</dt> 
<dd>Parameters for machine learning potentials as comma separated string with the style of key = values</dd> 
<dt><b>--moment</b></dt> 
<dd>Calculate moment of phonon states distribution</dd> 
<dt><b>--moment-order</b> MOMENT_ORDER</dt> 
<dd>Order of moment of phonon states distribution</dd> 
<dt><b>--nac</b></dt> 
<dd>Non-analytical term correction</dd> 
<dt><b>--nac-method</b> NAC_METHOD</dt> 
<dd>Non-analytical term correction method: Gonze (default) or Wang</dd> 
<dt><b>--nodiag</b></dt> 
<dd>Set displacements parallel to axes</dd> 
<dt><b>--nomeshsym</b></dt> 
<dd>Symmetry is not imposed for mesh sampling.</dd> 
<dt><b>--nosym</b></dt> 
<dd>Symmetry is not imposed.</dd> 
<dt><b>--nowritemesh</b></dt> 
<dd>Do not write mesh.yaml or mesh.hdf5</dd> 
<dt><b>-p</b>, <b>--plot</b></dt> 
<dd>Plot data</dd> 
<dt><b>--pa</b>, <b>--primitive-axis</b>, <b>--primitive-axes</b> PRIMITIVE_AXES [PRIMITIVE_AXES ...]</dt> 
<dd>Same as PRIMITIVE_AXES tag</dd> 
<dt><b>--pd</b>, <b>--projection-direction</b> PROJECTION_DIRECTION [PROJECTION_DIRECTION ...]</dt> 
<dd>Same as PROJECTION_DIRECTION tag</dd> 
<dt><b>--pdos</b> PDOS [PDOS ...]</dt> 
<dd>Same as PDOS tag</dd> 
<dt><b>--pm</b></dt> 
<dd>Set plus minus displacements</dd> 
<dt><b>--pr</b>, <b>--pretend-real</b></dt> 
<dd>Use imaginary frequency as real for thermal property calculation. For a testing purpose only, when a small amount of imaginary branches obtained.</dd> 
<dt><b>--pt</b>, <b>--projected-thermal-property</b></dt> 
<dd>Output projected thermal properties</dd> 
<dt><b>--pypolymlp</b></dt> 
<dd>Use pypolymlp for generating force constants</dd> 
<dt><b>--qpoints</b> QPOINTS [QPOINTS ...]</dt> 
<dd>Calculate at specified q-points</dd> 
<dt><b>--qpoints-format</b> QPOINTS_FORMAT</dt> 
<dd>Q-points output file-format</dd> 
<dt><b>--q-direction</b> NAC_Q_DIRECTION [NAC_Q_DIRECTION ...]</dt> 
<dd>Direction of q-vector perturbation used for NAC at q-&gt;0, and group velocity for degenerate phonon mode in q-points mode</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Print out smallest information</dd> 
<dt><b>--random-seed</b> RANDOM_SEED</dt> 
<dd>Random seed by a 32 bit unsigned integer</dd> 
<dt><b>--rd</b>, <b>--random-displacements</b> RANDOM_DISPLACEMENTS</dt> 
<dd>Number of supercells with random displacements or &quot;auto&quot;.</dd> 
<dt><b>--rd-auto-factor</b> RD_NUMBER_ESTIMATION_FACTOR</dt> 
<dd>Factor to estimate number of supercells with random displacements</dd> 
<dt><b>--rd-temperature</b> TEMPERATURE</dt> 
<dd>A temperature used to generate random displacements.</dd> 
<dt><b>--readfc</b></dt> 
<dd>Read force constants from file</dd> 
<dt><b>--readfc-format</b> READFC_FORMAT</dt> 
<dd>Force constants input file-format</dd> 
<dt><b>--read-qpoints</b></dt> 
<dd>Read QPOITNS</dd> 
<dt><b>--relax-atomic-positions</b></dt> 
<dd>Relax atomic positions using polynomial MLPs</dd> 
<dt><b>-s</b>, <b>--save</b></dt> 
<dd>Save plot data in pdf</dd> 
<dt><b>--sp</b>, <b>--save-params</b></dt> 
<dd>Save parameters that can run phonopy in phonopy_params.yaml.</dd> 
<dt><b>--show-irreps</b></dt> 
<dd>Show IR-Reps along with characters</dd> 
<dt><b>--sigma</b> SIGMA</dt> 
<dd>Smearing width for DOS</dd> 
<dt><b>--sscha</b> SSCHA_ITERATIONS</dt> 
<dd>Number of iterations in SSCHA calculation</dd> 
<dt><b>--symfc</b></dt> 
<dd>Use symfc for generating force constants</dd> 
<dt><b>--symmetry</b></dt> 
<dd>Check crystal symmetry</dd> 
<dt><b>-t</b>, <b>--thermal-property</b></dt> 
<dd>Output thermal properties</dd> 
<dt><b>--td</b>, <b>--thermal-displacements</b></dt> 
<dd>Output thermal displacements</dd> 
<dt><b>--tdm</b>, <b>--thermal-displacement-matrix</b></dt> 
<dd>Output thermal displacement matrices</dd> 
<dt><b>--tdm-cif</b>, <b>--thermal-displacement-matrix-cif</b> TEMPERATURE</dt> 
<dd>Write cif with aniso_U for which temperature is specified</dd> 
<dt><b>--temperature</b> TEMPERATURE</dt> 
<dd>(Deprecated) A temperature used to generate random displacements.</dd> 
<dt><b>--tmax</b> TMAX</dt> 
<dd>Maximum calculated temperature</dd> 
<dt><b>--tmin</b> TMIN</dt> 
<dd>Minimum calculated temperature</dd> 
<dt><b>--tolerance</b> SYMMETRY_TOLERANCE</dt> 
<dd>Symmetry tolerance to search</dd> 
<dt><b>--trigonal</b></dt> 
<dd>Set displacements of all trigonal axes</dd> 
<dt><b>--tstep</b> TSTEP</dt> 
<dd>Calculated temperature step</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Detailed information is shown.</dd> 
<dt><b>--wien2k-p1</b></dt> 
<dd>Assume Wien2k structs with displacements are P1</dd> 
<dt><b>--writefc</b></dt> 
<dd>Write FORCE_CONSTANTS</dd> 
<dt><b>--writefc-format</b> WRITEFC_FORMAT</dt> 
<dd>Force constants output file-format</dd> 
<dt><b>--writedm</b></dt> 
<dd>Write dynamical matrices. This has to be used with QPOINTS setting (or <b>--qpoints</b>)</dd> 
<dt><b>--xyz-projection</b></dt> 
<dd>Project PDOS x, y, z directions in Cartesian coordinates</dd>
</dl>
