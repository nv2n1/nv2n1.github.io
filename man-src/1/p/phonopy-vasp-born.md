---
title: "phonopy-vasp-born(1)"
name: "phonopy-vasp-born"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phonopy-vasp-born/"
description: "phonopy-vasp-born – manual page for phonopy-vasp-born 2.48.0"
---

<p>phonopy-vasp-born – manual page for phonopy-vasp-born 2.48.0</p> <h2>DESCRIPTION</h2>
<p>usage: phonopy-vasp-born [-h] [--dim SUPERCELL_MATRIX] [--pa PRIMITIVE_AXES]</p>
<dl> 
<dt>[--nost] [--tolerance SYMPREC] [--outcar]</dt> 
<dd>[filenames ...]</dd>
</dl>
<p>Phonopy vasp-born command-line-tool</p> <h3>positional arguments:</h3>
<dl> 
<dt>filenames</dt> 
<dd>Filenames: vasprun.xml or OUTCAR and POSCAR</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--dim</b> SUPERCELL_MATRIX</dt> 
<dd>Same behavior as DIM tag</dd> 
<dt><b>--pa</b>, <b>--primitive-axis</b>, <b>--primitive-axes</b> PRIMITIVE_AXES</dt> 
<dd>Same as PRIMITIVE_AXES tags</dd> 
<dt><b>--nost</b>, <b>--no-symmetrize-tensors</b></dt> 
<dd>Prevent from symmetrizing tensors</dd> 
<dt><b>--tolerance</b> SYMPREC</dt> 
<dd>Symmetry tolerance to search</dd> 
<dt><b>--outcar</b></dt> 
<dd>Read OUTCAR instead of vasprun.xml. POSCAR is necessary in this case.</dd>
</dl>
