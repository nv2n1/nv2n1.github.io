---
title: "vasp2cif(1)"
name: "vasp2cif"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vasp2cif/"
description: "vasp2cif – tool to make CIF format files out of VASP POSCAR+POTCAR/OUTCAR files"
---

<p>vasp2cif – tool to make CIF format files out of VASP POSCAR+POTCAR/OUTCAR files</p> <h2>SYNOPSIS</h2>
<pre><code>vasp2cif [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print CIF to stdout</dd> 
<dt><b>-o</b> FILE, <b>--output</b>=<i>FILE</i></dt> 
<dd>Save CIF to named file</dd> 
<dt><b>-e</b> list of elements, <b>--elements</b>=<i>list</i> of elements</dt> 
<dd>Supply elements if no POTCAR is present. Example: <b>--elements=</b>&quot;Fe,Co,Ni&quot;</dd> 
<dt><b>--occupancies</b>=<i>list</i> of occupanciess</dt> 
<dd>Supply concentrations of elements. Must match the elements in POSCAR. Example: <b>--occupancies=</b>&quot;1.0,0.5,0.5&quot;</dd> 
<dt><b>--displacement-vector</b>=<i>[x</i>,y,z]</dt> 
<dd>A vector in relative coordinates with which to displace all atoms before outputting to .cif file.</dd> 
<dt><b>--findsym-tolerance</b>=<i>FINDSYMTOL</i></dt> 
<dd>Tolerance used for FINDSYM (default=0, minimal value).</dd> 
<dt><b>--no-findsym</b></dt> 
<dd>Don't run FINDSYM to find symmetry of the crystal.</dd>
</dl>
