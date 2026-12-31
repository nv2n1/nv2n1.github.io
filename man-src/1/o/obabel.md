---

title: "obabel(1)"
name: "obabel"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obabel/"
description: "obabel – a converter for chemistry and molecular modeling data files"
---

<p><code>obabel</code> – a converter for chemistry and molecular modeling data files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>obabel</code></td> <td>[<code>-H</code> <var>help-options</var>]</td> </tr>
</table><table> <tr> <td><code>obabel</code></td> <td>[<var>OPTIONS</var>] [<code>-i</code> <var>input-type</var> | <code>-</code>: &quot;<var>SMILES-string</var>&quot;] <var>infile</var> [<code>-o</code> <var>output-type</var>] <code>-O</code> <var>outfile</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>obabel</code> is a cross-platform program designed to interconvert between many file formats used in molecular modeling and computational chemistry and related areas.</p>
<p>Open Babel is also a complete programmers toolkit for developing chemistry software. For more information, se the Open Babel web pages &lt;<b>http://openbabel.org/</b>&gt;.</p> <h2>OPTIONS</h2>
<p>If only input and output files are given, Open Babel will guess the file type from the filename extension.</p>
<dl> 
<dt><code>-</code>: &quot;<var>SMILES-string</var>&quot;</dt> 
<dd>Enter SMILES string and use it in place of an input file. The SMILES string should be enclosed in quotation marks. More than one can be used, and a molecule title can be included if enclosed in quotes.</dd> 
<dt><code>-a</code> <var>options</var></dt> 
<dd>Format-specific input options. See <code>-H</code> <var>format-ID</var> for options allowed by a particular format</dd> 
<dt><code>--addtotitle</code></dt> 
<dd>Append text to the current molecule title</dd> 
<dt><code>--addformula</code></dt> 
<dd>Append the molecular formula after the current molecule title</dd> 
<dt><code>-b</code></dt> 
<dd>Convert dative bonds: e.g., [N+]([O-])=O to N(=O)=O</dd> 
<dt><code>-c</code></dt> 
<dd>Center atomic coordinates at (0,0,0)</dd> 
<dt><code>-C</code></dt> 
<dd>Combine molecules in first file with others having the same name</dd> 
<dt><code>-e</code></dt> 
<dd>Continue after errors</dd> 
<dt><code>-d</code></dt> 
<dd>Delete Hydrogens</dd> 
<dt><code>---errorlevel</code> <var>2</var></dt> 
<dd>Filter the level of errors and warnings displayed: <br/> 1 = critical errors only <br/> 2 = include warnings too (default) <br/> 3 = include informational messages too <br/> 4 = include &quot;audit log&quot; messages of changes to data <br/> 5 = include debugging messages too</dd> 
<dt><code>-f</code> <var>#</var></dt> 
<dd>For multiple entry input, start import with molecule # as the first entry</dd> 
<dt><code>-F</code></dt> 
<dd>Output the available fingerprint types</dd> 
<dt><code>-h</code></dt> 
<dd>Add hydrogens</dd> 
<dt><code>-H</code></dt> 
<dd>Output usage information</dd> 
<dt><code>-H</code> <var>format-ID</var></dt> 
<dd>Output formatting information and options for format specified</dd> 
<dt><code>-Hall</code></dt> 
<dd>Output formatting information and options for all formats</dd> 
<dt><code>-i&lt;format-ID&gt;</code></dt> 
<dd>Specifies input format, see below for the available formats</dd> 
<dt><code>-j</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--join</code></dt> 
<dd>Join all input molecules into a single output molecule entry</dd> 
<dt><code>-k</code></dt> 
<dd>Translate computational chemistry modeling keywords (e.g., GAMESS and Gaussian)</dd> 
<dt><code>-m</code></dt> 
<dd>Produce multiple output files, to allow: <ul> <li>Splitting one input file - put each molecule into consecutively numbered output files</li> <li>Batch conversion - convert each of multiple input files into a specified output format</li> </ul> </dd> 
<dt><code>-l</code> <var>#</var></dt> 
<dd>For multiple entry input, stop import with molecule # as the last entry</dd> 
<dt><code>-o</code> <var>format-ID</var></dt> 
<dd>Specifies output format, see below for the available formats</dd> 
<dt><code>-O</code> <var>outfile</var></dt> 
<dd>Specify the output file. This option applies to <code>obabel</code> only.</dd> 
<dt><code>-p</code></dt> 
<dd>Add Hydrogens appropriate for pH (use transforms in phmodel.txt)</dd> 
<dt><code>--property</code></dt> 
<dd>Add or replace a property (e.g., in an MDL SD file)</dd> 
<dt><code>-s</code> <var>SMARTS</var></dt> 
<dd>Convert only molecules matching the SMARTS pattern specified</dd> 
<dt><code>--separate</code></dt> 
<dd>Separate disconnected fragments into individual molecular records</dd> 
<dt><code>-t</code></dt> 
<dd>All input files describe a single molecule</dd> 
<dt><code>--title</code> <var>title</var></dt> 
<dd>Add or replace molecular title</dd> 
<dt><code>-x</code> <var>options</var></dt> 
<dd>Format-specific output options. See <code>-H</code> <var>format-ID</var> for options allowed by a particular format</dd> 
<dt><code>-v</code> <var>SMARTS</var></dt> 
<dd>Convert only molecules <b>NOT</b> matching SMARTS pattern specified</dd> 
<dt><code>-V</code></dt> 
<dd>Output version number and exit</dd> 
<dt><code>-z</code></dt> 
<dd>Compress the output with gzip</dd>
</dl> <h2>FILE FORMATS</h2>
<p>The following formats are currently supported by Open Babel:</p>
<ul> <li>acr -- Carine ASCI Crystal</li> <li>alc -- Alchemy format</li> <li>arc -- Accelrys/MSI Biosym/Insight II CAR format [Read-only]</li> <li>bgf -- MSI BGF format</li> <li>box -- Dock 3.5 Box format</li> <li>bs -- Ball and Stick format</li> <li>c3d1 -- Chem3D Cartesian 1 format</li> <li>c3d2 -- Chem3D Cartesian 2 format</li> <li>caccrt -- Cacao Cartesian format</li> <li>cache -- CAChe MolStruct format [Write-only]</li> <li>cacint -- Cacao Internal format [Write-only]</li> <li>can -- Canonical SMILES format</li> <li>car -- Accelrys/MSI Biosym/Insight II CAR format [Read-only]</li> <li>ccc -- CCC format [Read-only]</li> <li>cdx -- ChemDraw binary format [Read-only]</li> <li>cdxml -- ChemDraw CDXML format</li> <li>cht -- Chemtool format [Write-only]</li> <li>cif -- Crystallographic Information File</li> <li>cml -- Chemical Markup Language</li> <li>cmlr -- CML Reaction format</li> <li>com -- Gaussian Cartesian Input [Write-only]</li> <li>copy -- Copies raw text [Write-only]</li> <li>crk2d -- Chemical Resource Kit 2D diagram format</li> <li>crk3d -- Chemical Resource Kit 3D format</li> <li>csr -- Accelrys/MSI Quanta CSR format [Write-only]</li> <li>cssr -- CSD CSSR format [Write-only]</li> <li>ct -- ChemDraw Connection Table format</li> <li>dmol -- DMol3 coordinates format</li> <li>ent -- Protein Data Bank format</li> <li>fa -- FASTA format [Write-only]</li> <li>fasta -- FASTA format [Write-only]</li> <li>fch -- Gaussian formatted checkpoint file format [Read-only]</li> <li>fchk -- Gaussian formatted checkpoint file format [Read-only]</li> <li>fck -- Gaussian formatted checkpoint file format [Read-only]</li> <li>feat -- Feature format</li> <li>fh -- Fenske-Hall Z-Matrix format [Write-only]</li> <li>fix -- SMILES FIX format [Write-only]</li> <li>fpt -- Fingerprint format [Write-only]</li> <li>fract -- Free Form Fractional format</li> <li>fs -- Open Babel FastSearching database</li> <li>fsa -- FASTA format [Write-only]</li> <li>g03 -- Gaussian 98/03 Output [Read-only]</li> <li>g98 -- Gaussian 98/03 Output [Read-only]</li> <li>gam -- GAMESS Output [Read-only]</li> <li>gamin -- GAMESS Input [Write-only]</li> <li>gamout -- GAMESS Output [Read-only]</li> <li>gau -- Gaussian Cartesian Input [Write-only]</li> <li>gjc -- Gaussian Cartesian Input [Write-only]</li> <li>gjf -- Gaussian Cartesian Input [Write-only]</li> <li>gpr -- Ghemical format</li> <li>gr96 -- GROMOS96 format [Write-only]</li> <li>gzmat -- Gaussian Z-Matrix Input</li> <li>hin -- HyperChem HIN format</li> <li>inchi -- IUPAC InChI [Write-only]</li> <li>inp -- GAMESS Input [Write-only]</li> <li>ins -- ShelX format [Read-only]</li> <li>jin -- Jaguar input format [Write-only]</li> <li>jout -- Jaguar output format [Read-only]</li> <li>mdl -- MDL MOL format</li> <li>mmd -- MacroModel format</li> <li>mmod -- MacroModel format</li> <li>mol -- MDL MOL format</li> <li>mol2 -- Sybyl Mol2 format</li> <li>molreport -- Open Babel molecule report [Write-only]</li> <li>moo -- MOPAC Output format [Read-only]</li> <li>mop -- MOPAC Cartesian format</li> <li>mopcrt -- MOPAC Cartesian format</li> <li>mopin -- MOPAC Internal</li> <li>mopout -- MOPAC Output format [Read-only]</li> <li>mpc -- MOPAC Cartesian format</li> <li>mpd -- Sybyl descriptor format [Write-only]</li> <li>mpqc -- MPQC output format [Read-only]</li> <li>mpqcin -- MPQC simplified input format [Write-only]</li> <li>nw -- NWChem input format [Write-only]</li> <li>nwo -- NWChem output format [Read-only]</li> <li>pc -- PubChem format [Read-only]</li> <li>pcm -- PCModel format</li> <li>pdb -- Protein Data Bank format</li> <li>pov -- POV-Ray input format [Write-only]</li> <li>pqs -- Parallel Quantum Solutions format</li> <li>prep -- Amber Prep format [Read-only]</li> <li>qcin -- Q-Chem input format [Write-only]</li> <li>qcout -- Q-Chem output format [Read-only]</li> <li>report -- Open Babel report format [Write-only]</li> <li>res -- ShelX format [Read-only]</li> <li>rxn -- MDL RXN format</li> <li>sd -- MDL MOL format</li> <li>sdf -- MDL MOL format</li> <li>smi -- SMILES format</li> <li>sy2 -- Sybyl Mol2 format</li> <li>tdd -- Thermo format</li> <li>test -- Test format [Write-only]</li> <li>therm -- Thermo format</li> <li>tmol -- TurboMole Coordinate format</li> <li>txyz -- Tinker MM2 format [Write-only]</li> <li>unixyz -- UniChem XYZ format</li> <li>vmol -- ViewMol format</li> <li>xed -- XED format [Write-only]</li> <li>xml -- General XML format [Read-only]</li> <li>xyz -- XYZ cartesian coordinates format</li> <li>yob -- YASARA.org YOB format</li> <li>zin -- ZINDO input format [Write-only]</li>
</ul> <h2>FORMAT OPTIONS</h2>
<p>Individual file formats may have additional formatting options.</p>
<p>Input format options are preceded by 'a', e.g. -as</p>
<p>Output format options are preceded by 'x', e.g. -xn</p>
<p>For further specific information and options, use -H&lt;format-type&gt; <br/> e.g., -Hcml</p> <h2>EXAMPLES</h2>
<p>Standard conversion:</p>
<p><code>obabel ethanol.xyz -Oethanol.pdb</code></p><p>Conversion from a SMI file in STDIN to a Mol2 file written to STDOUT:</p><p><code>obabel -ismi -omol2</code></p><p>Split a multi-molecule file into new1.smi, new2.smi, etc.:</p><p><code>obabel infile.mol -Onew.smi -m</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-obenergy/">obenergy</a>(1), <a href="/docs/linux/man/1-obfit/">obfit</a>(1), <a href="/docs/linux/man/1-obgrep/">obgrep</a>(1), <a href="/docs/linux/man/1-obminimize/">obminimize</a>(1), <a href="/docs/linux/man/1-obprop/">obprop</a>(1), <a href="/docs/linux/man/1-obrotate/">obrotate</a>(1), <a href="/docs/linux/man/1-obrotamer/">obrotamer</a>(1). The web pages for Open Babel can be found at: &lt;<b>http://openbabel.org/</b>&gt;</p> <h2>AUTHORS</h2>
<p>A cast of many, including the currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see &lt;<b>http://openbabel.org/wiki/THANKS</b>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2001 by OpenEye Scientific Software, Inc. <br/> Some portions Copyright (C) 2001-2007 by Geoffrey R. Hutchison</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
