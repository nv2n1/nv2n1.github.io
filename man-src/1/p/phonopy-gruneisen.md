---
title: "phonopy-gruneisen(1)"
name: "phonopy-gruneisen"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phonopy-gruneisen/"
description: "phonopy-gruneisen – manual page for phonopy-gruneisen 2.48.0"
---

<p>phonopy-gruneisen – manual page for phonopy-gruneisen 2.48.0</p> <h2>DESCRIPTION</h2>
<p>usage: phonopy-gruneisen [-h] [--abacus] [--abinit] [--aims] [--castep]</p>
<dl> 
<dt>[--cp2k] [--crystal] [--dftb+] [--elk] [--fleur]</dt> 
<dd>[--lammps] [--qlm] [--qe] [--siesta] [--turbomole] [--vasp] [--wien2k] [--pwmat] [--band BAND_PATHS] [--band_points BAND_POINTS] [-c FILE] [--color COLOR_SCHEME] [--cutoff CUTOFF_FREQUENCY] [--dim SUPERCELL_DIMENSION] [--factor FACTOR] [--hdf5] [--gc] [--marker MARKER] [--markersize MARKERSIZE] [--mass MASSES] [--mp SAMPLING_MESH] [--nac] [--nomeshsym] [-o OUTPUT_FILENAME] [-p] [--pa PRIMITIVE_AXES] [--q_cutoff CUTOFF_WAVE_VECTOR] [--readfc] [-s] [--delta-strain DELTA_STRAIN] [-t TITLE] [--tmax TMAX] [--tmin TMIN] [--tolerance SYMPREC] [--tstep TSTEP] [dirnames ...]</dd>
</dl>
<p>Phonopy gruneisen command-line-tool</p> <h3>positional arguments:</h3>
<dl> 
<dt>dirnames</dt> 
<dd>Directory names of phonons with three different volumes (0, +, -)</dd>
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
<dt><b>--band</b> BAND_PATHS</dt> 
<dd>Band paths in reduced coordinates</dd> 
<dt><b>--band_points</b> BAND_POINTS</dt> 
<dd>Number of sampling points in a segment of band path</dd> 
<dt><b>-c</b>, <b>--cell</b> FILE</dt> 
<dd>Read unit cell</dd> 
<dt><b>--color</b> COLOR_SCHEME</dt> 
<dd>Color scheme</dd> 
<dt><b>--cutoff</b> CUTOFF_FREQUENCY</dt> 
<dd>Plot above this cutoff frequency for mesh sampling mode.</dd> 
<dt><b>--dim</b> SUPERCELL_DIMENSION</dt> 
<dd>Same behavior as DIM tag</dd> 
<dt><b>--factor</b> FACTOR</dt> 
<dd>Conversion factor to favorite frequency unit</dd> 
<dt><b>--hdf5</b></dt> 
<dd>Use hdf5 to read force constants and store results</dd> 
<dt><b>--gc</b>, <b>--gamma_center</b></dt> 
<dd>Set mesh as Gamma center</dd> 
<dt><b>--marker</b> MARKER</dt> 
<dd>Marker for plot (matplotlib)</dd> 
<dt><b>--markersize</b> MARKERSIZE</dt> 
<dd>Markersize for plot in points (matplotlib)</dd> 
<dt><b>--mass</b> MASSES</dt> 
<dd>Same as MASS tag</dd> 
<dt><b>--mp</b>, <b>--mesh</b> SAMPLING_MESH</dt> 
<dd>Sampling mesh</dd> 
<dt><b>--nac</b></dt> 
<dd>Non-analytical term correction</dd> 
<dt><b>--nomeshsym</b></dt> 
<dd>Symmetry is not imposed for mesh sampling.</dd> 
<dt><b>-o</b>, <b>--output</b> OUTPUT_FILENAME</dt> 
<dd>Output filename of PDF plot</dd> 
<dt><b>-p</b>, <b>--plot</b></dt> 
<dd>Plot data</dd> 
<dt><b>--pa</b>, <b>--primitive-axis</b>, <b>--primitive-axes</b> PRIMITIVE_AXES</dt> 
<dd>Same as PRIMITIVE_AXES tags</dd> 
<dt><b>--q_cutoff</b> CUTOFF_WAVE_VECTOR</dt> 
<dd>Acoustic modes inside cutoff wave vector is treated.</dd> 
<dt><b>--readfc</b></dt> 
<dd>Read FORCE_CONSTANTS</dd> 
<dt><b>-s</b>, <b>--save</b></dt> 
<dd>Save plot data in pdf</dd> 
<dt><b>--delta-strain</b> DELTA_STRAIN</dt> 
<dd>Delta strain instead of using delta-V/V</dd> 
<dt><b>-t</b>, <b>--title</b> TITLE</dt> 
<dd>Title of plot</dd> 
<dt><b>--tmax</b> TMAX</dt> 
<dd>Maximum calculated temperature</dd> 
<dt><b>--tmin</b> TMIN</dt> 
<dd>Minimum calculated temperature</dd> 
<dt><b>--tolerance</b> SYMPREC</dt> 
<dd>Symmetry tolerance to search</dd> 
<dt><b>--tstep</b> TSTEP</dt> 
<dd>Calculated temperature step</dd>
</dl>
