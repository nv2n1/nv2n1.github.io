---
title: "cif2hkl(1)"
name: "cif2hkl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif2hkl/"
description: "cif2hkl – cif2hkl"
---

<p>cif2hkl – cif2hkl</p> <h2>SYNOPSIS</h2>
<pre><code>cif2hkl [options][-o outfile] file1 file2 ...</code></pre><h2>DESCRIPTION</h2>
<p>Action: Read a CIF/CFL/SHX/PCR crystallographic description</p>
<dl> 
 
<dd>and generates a HKL F^2 reflection list.</dd>
</dl>
<p>Input:</p>
<dl> 
<dt>file1...</dt> 
<dd>Input file in CIF, PCR, CFL, SHX, INS, RES format.</dd> 
<dt>The file format is determined from its extension</dt> 
<dd>.CIF Crystallographic Information File .PCR/.CFL FullProf file .SHX/.INS/.RES ShelX file</dd>
</dl>
<p>Output:</p>
<dl> 
 
<dd>a file with readable header, and reflection list with columns</dd> 
 
<dd>[ H K L Multiplicity Sin(Theta/Lambda) d_spacing |F|^2 ]</dd>
</dl>
<p>Options:</p>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show this help</dd> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>Display program version</dd> 
<dt><b>--out</b> FILE, <b>-o</b> FILE</dt> 
<dd>Specify the name of the next output file. Default is to add .hkl to the initial file name.</dd> 
<dt><b>--lambda</b> LAMBDA, <b>-l</b> LAMBDA</dt> 
<dd>Set the incoming probe wavelength [Angs]. Default is 0.5</dd> 
<dt><b>--powder</b>, <b>-p</b></dt> 
<dd>Generate a list of unique HKL reflections (for powders). Default.</dd> 
<dt><b>--xtal</b>, <b>-x</b></dt> 
<dd>Generate a list of all HKL reflections (for single crystals).</dd> 
<dt><b>--mode</b> MODE, <b>-m</b> MODE</dt> 
<dd>Generate structure factors for given probe, where MODE is NUC=neutron(default) XRA=xrays ELE=electrons</dd> 
<dt><b>--verbose</b></dt> 
<dd>Display processing details.</dd> 
<dt><b>--no-output-files</b></dt> 
<dd>Just read the CIF/CFL/ShelX file (for checking).</dd>
</dl>
<p>Example: ./cif2hkl <b>--powder</b> <b>--mode</b> NUC <b>-o</b> CaF2.laz CaF2.cfl</p>
