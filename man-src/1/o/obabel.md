---

title: "obabel(1)"
name: "obabel"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obabel/"
description: "babel , obabel – a converter for chemistry and molecular modeling data files"
---

<p> <code>babel , obabel</code> &#8211; a converter for chemistry and molecular modeling data files</p>
<h2>SYNOPSIS</h2>
<p> [-<code>H </code><i>help-options</i> ]<br/>
 [<i>OPTIONS</i> ] [-<code>i </code><i>input-type</i> ] <i>infile</i> [-<code>o </code><i>output-type</i> ] <i>outfile</i> </p>
<p><code>obabel</code> [-<code>H </code><i>help-options</i> ]<br/>
<code>obabel</code> [<i>OPTIONS</i> ] [-<code>i </code><i>input-type | &#8211;</i><code>: Qo </code><i>SMILES-string Qc </i><i>infile</i> ] [-<code>o </code><i>output-type</i> ] &#8211;<code>O </code><i>outfile</i></p>
<h2>DESCRIPTION</h2>
<p> is a cross-platform program designed to interconvert between many file formats used in molecular modeling and computational chemistry and related areas. </p>
<p> <code>obabel</code> and are slightly different. The first is closer to the normal Unix convention for commandline programs and more flexible when the user needs to specify parameter values on options. With <code>babel</code> this only works when the option is the last on the line; with <code>obabel</code> no such restriction applies. It further has a shortcut for entering SMILES strings, which can be used in place of an input file. </p>
<p> Open Babel is also a complete programmers toolkit for developing chemistry software. For more information, se the Open Babel web pages &lt;<code><a rel="nofollow" href="http://openbabel.org/">http://openbabel.org/</a></code>&gt;.</p>
<h2>OPTIONS</h2>
<p> If only input and output files are given, Open Babel will guess the file type from the filename extension.</p>
<dl>
<dt><code>-: Qo </code><i>SMILES-string Qc </i>Enter SMILES string and use it in place of an input file. The SMILES string</dt>
<dd> should be enclosed in quotation marks. More than one can be used, and a molecule title can be included if enclosed in quotes.</dd>
<dt><code>-a </code><i>options</i></dt>
<dd> Format-specific input options. See &#8211;<code>H </code><i>format-ID </i> for options allowed by a particular format</dd>
<dt><code>--addtotitle</code></dt>
<dd> Append text to the current molecule title</dd>
<dt><code>--addformula</code></dt>
<dd> Append the molecular formula after the current molecule title</dd>
<dt><code>-b</code></dt>
<dd> Convert dative bonds: e.g., [N+]([O-])=O to N(=O)=O</dd>
<dt><code>-c</code></dt>
<dd> Center atomic coordinates at (0,0,0)</dd>
<dt><code>-C</code></dt>
<dd> Combine molecules in first file with others having the same name</dd>
<dt><code>-e</code></dt>
<dd> Continue after errors</dd>
<dt><code>-d</code></dt>
<dd> Delete Hydrogens</dd>
<dt><code>&#8212;errorlevel </code><i>2</i></dt>
<dd> Filter the level of errors and warnings displayed: </dd>
<p>&nbsp;1&nbsp;=&nbsp;critical errors only<br/>
&nbsp;2&nbsp;=&nbsp;include warnings too&nbsp;(default)<br/>
&nbsp;3&nbsp;=&nbsp;include informational messages too<br/>
&nbsp;4&nbsp;=&nbsp;include&nbsp;&quot;audit log&quot;&nbsp;messages of changes to data<br/>
&nbsp;5&nbsp;=&nbsp;include debugging messages too</p>
<dt><code>-f </code><i>file &#8230;</i></dt>
<dd> For multiple entry input, start import with molecule # as the first entry</dd>
<dt><code>-F</code></dt>
<dd> Output the available fingerprint types</dd>
<dt><code>-h</code></dt>
<dd> Add hydrogens</dd>
<dt><code>-H</code></dt>
<dd> Output usage information</dd>
<dt><code>-H </code><i>format-ID</i></dt>
<dd> Output formatting information and options for format specified</dd>
<dt><code>-Hall</code></dt>
<dd> Output formatting information and options for all formats</dd>
<dt><code>-i&lt;format-ID&gt;</code></dt>
<dd> Specifies input format, see below for the available formats</dd>
<dt><code>-j</code></dt>
<dt><code>--join</code></dt>
<dd> Join all input molecules into a single output molecule entry</dd>
<dt><code>-k</code></dt>
<dd> Translate computational chemistry modeling keywords (e.g., GAMESS and Gaussian)</dd>
<dt><code>-m</code></dt>
<dd> Produce multiple output files, to allow:</dd>
<dl>
<dt><code>Splitting one input file -- put each molecule into consecutively</code></dt>
<dd> numbered output files</dd>
<dt><code>Batch conversion -- convert each of multiple input files into a</code></dt>
<dd> specified output format</dd></dl>
<dt><code>-l </code><i>file &#8230;</i></dt>
<dd> For multiple entry input, stop import with molecule # as the last entry</dd>
<dt><code>-o </code><i>format-ID</i></dt>
<dd> Specifies output format, see below for the available formats</dd>
<dt><code>-O </code><i>outfile</i></dt>
<dd> Specify the output file. This option applies to <code>obabel</code> only.</dd>
<dt><code>-p</code></dt>
<dd> Add Hydrogens appropriate for pH (use transforms in phmodel.txt)</dd>
<dt><code>--property </code></dt>
<dd> Add or replace a property (e.g., in an MDL SD file)</dd>
<dt><code>-s </code><i>SMARTS</i></dt>
<dd> Convert only molecules matching the SMARTS pattern specified</dd>
<dt><code>--separate</code></dt>
<dd> Separate disconnected fragments into individual molecular records</dd>
<dt><code>-t</code></dt>
<dd> All input files describe a single molecule</dd>
<dt><code>--title </code><i>title</i></dt>
<dd> Add or replace molecular title</dd>
<dt><code>-x </code><i>options</i></dt>
<dd> Format-specific output options. See &#8211;<code>H </code><i>format-ID</i> for options allowed by a particular format</dd>
<dt><code>-v </code><i>SMARTS</i></dt>
<dd> Convert only molecules <code>NOT</code> matching SMARTS pattern specified</dd>
<dt><code>-V</code></dt>
<dd> Output version number and exit</dd>
<dt><code>-z</code></dt>
<dd> Compress the output with gzip</dd></dl>
<h2>FILE FORMATS</h2>
<p> The following formats are currently supported by Open Babel:</p>
<dl>
<dt><code>acr &#8212; Carine ASCI Crystal</code></dt>
<dt><code>alc &#8212; Alchemy format</code></dt>
<dt><code>arc &#8212; Accelrys/MSI Biosym/Insight II CAR format [Read-only]</code></dt>
<dt><code>bgf &#8212; MSI BGF format</code></dt>
<dt><code>box &#8212; Dock 3.5 Box format</code></dt>
<dt><code>bs &#8212; Ball and Stick format</code></dt>
<dt><code>c3d1 &#8212; Chem3D Cartesian 1 format</code></dt>
<dt><code>c3d2 &#8212; Chem3D Cartesian 2 format</code></dt>
<dt><code>caccrt &#8212; Cacao Cartesian format</code></dt>
<dt><code>cache &#8212; CAChe MolStruct format [Write-only]</code></dt>
<dt><code>cacint &#8212; Cacao Internal format [Write-only]</code></dt>
<dt><code>can &#8212; Canonical SMILES format</code></dt>
<dt><code>car &#8212; Accelrys/MSI Biosym/Insight II CAR format [Read-only]</code></dt>
<dt><code>ccc &#8212; CCC format [Read-only]</code></dt>
<dt><code>cdx &#8212; ChemDraw binary format [Read-only]</code></dt>
<dt><code>cdxml &#8212; ChemDraw CDXML format</code></dt>
<dt><code>cht &#8212; Chemtool format [Write-only]</code></dt>
<dt><code>cif &#8212; Crystallographic Information File</code></dt>
<dt><code>cml &#8212; Chemical Markup Language</code></dt>
<dt><code>cmlr &#8212; CML Reaction format</code></dt>
<dt><code>com &#8212; Gaussian 98/03 Cartesian Input [Write-only]</code></dt>
<dt><code>copy &#8212; Copies raw text [Write-only]</code></dt>
<dt><code>crk2d &#8212; Chemical Resource Kit 2D diagram format</code></dt>
<dt><code>crk3d &#8212; Chemical Resource Kit 3D format</code></dt>
<dt><code>csr &#8212; Accelrys/MSI Quanta CSR format [Write-only]</code></dt>
<dt><code>cssr &#8212; CSD CSSR format [Write-only]</code></dt>
<dt><code>ct &#8212; ChemDraw Connection Table format </code></dt>
<dt><code>dmol &#8212; DMol3 coordinates format</code></dt>
<dt><code>ent &#8212; Protein Data Bank format</code></dt>
<dt><code>fa &#8212; FASTA format [Write-only]</code></dt>
<dt><code>fasta &#8212; FASTA format [Write-only]</code></dt>
<dt><code>fch &#8212; Gaussian formatted checkpoint file format [Read-only]</code></dt>
<dt><code>fchk &#8212; Gaussian formatted checkpoint file format [Read-only]</code></dt>
<dt><code>fck &#8212; Gaussian formatted checkpoint file format [Read-only]</code></dt>
<dt><code>feat &#8212; Feature format</code></dt>
<dt><code>fh &#8212; Fenske-Hall Z-Matrix format [Write-only]</code></dt>
<dt><code>fix &#8212; SMILES FIX format [Write-only]</code></dt>
<dt><code>fpt &#8212; Fingerprint format [Write-only]</code></dt>
<dt><code>fract &#8212; Free Form Fractional format</code></dt>
<dt><code>fs &#8212; Open Babel FastSearching database</code></dt>
<dt><code>fsa &#8212; FASTA format [Write-only]</code></dt>
<dt><code>g03 &#8212; Gaussian 98/03 Output [Read-only]</code></dt>
<dt><code>g98 &#8212; Gaussian 98/03 Output [Read-only]</code></dt>
<dt><code>gam &#8212; GAMESS Output [Read-only]</code></dt>
<dt><code>gamin &#8212; GAMESS Input [Write-only]</code></dt>
<dt><code>gamout &#8212; GAMESS Output [Read-only]</code></dt>
<dt><code>gau &#8212; Gaussian 98/03 Cartesian Input [Write-only]</code></dt>
<dt><code>gjc &#8212; Gaussian 98/03 Cartesian Input [Write-only]</code></dt>
<dt><code>gjf &#8212; Gaussian 98/03 Cartesian Input [Write-only]</code></dt>
<dt><code>gpr &#8212; Ghemical format</code></dt>
<dt><code>gr96 &#8212; GROMOS96 format [Write-only]</code></dt>
<dt><code>hin &#8212; HyperChem HIN format</code></dt>
<dt><code>inchi &#8212; IUPAC InChI [Write-only]</code></dt>
<dt><code>inp &#8212; GAMESS Input [Write-only]</code></dt>
<dt><code>ins &#8212; ShelX format [Read-only]</code></dt>
<dt><code>jin &#8212; Jaguar input format [Write-only]</code></dt>
<dt><code>jout &#8212; Jaguar output format [Read-only]</code></dt>
<dt><code>mdl &#8212; MDL MOL format</code></dt>
<dt><code>mmd &#8212; MacroModel format</code></dt>
<dt><code>mmod &#8212; MacroModel format</code></dt>
<dt><code>mol &#8212; MDL MOL format</code></dt>
<dt><code>mol2 &#8212; Sybyl Mol2 format</code></dt>
<dt><code>molreport &#8212; Open Babel molecule report [Write-only]</code></dt>
<dt><code>moo &#8212; MOPAC Output format [Read-only]</code></dt>
<dt><code>mop &#8212; MOPAC Cartesian format</code></dt>
<dt><code>mopcrt &#8212; MOPAC Cartesian format</code></dt>
<dt><code>mopin &#8212; MOPAC Internal</code></dt>
<dt><code>mopout &#8212; MOPAC Output format [Read-only]</code></dt>
<dt><code>mpc &#8212; MOPAC Cartesian format</code></dt>
<dt><code>mpd &#8212; Sybyl descriptor format [Write-only]</code></dt>
<dt><code>mpqc &#8212; MPQC output format [Read-only]</code></dt>
<dt><code>mpqcin &#8212; MPQC simplified input format [Write-only]</code></dt>
<dt><code>nw &#8212; NWChem input format [Write-only]</code></dt>
<dt><code>nwo &#8212; NWChem output format [Read-only]</code></dt>
<dt><code>pc &#8212; PubChem format [Read-only]</code></dt>
<dt><code>pcm &#8212; PCModel format</code></dt>
<dt><code>pdb &#8212; Protein Data Bank format</code></dt>
<dt><code>pov &#8212; POV-Ray input format [Write-only]</code></dt>
<dt><code>pqs &#8212; Parallel Quantum Solutions format</code></dt>
<dt><code>prep &#8212; Amber Prep format [Read-only]</code></dt>
<dt><code>qcin &#8212; Q-Chem input format [Write-only]</code></dt>
<dt><code>qcout &#8212; Q-Chem output format [Read-only]</code></dt>
<dt><code>report &#8212; Open Babel report format [Write-only]</code></dt>
<dt><code>res &#8212; ShelX format [Read-only]</code></dt>
<dt><code>rxn &#8212; MDL RXN format</code></dt>
<dt><code>sd &#8212; MDL MOL format</code></dt>
<dt><code>sdf &#8212; MDL MOL format</code></dt>
<dt><code>smi &#8212; SMILES format</code></dt>
<dt><code>sy2 &#8212; Sybyl Mol2 format</code></dt>
<dt><code>tdd &#8212; Thermo format</code></dt>
<dt><code>test &#8212; Test format [Write-only]</code></dt>
<dt><code>therm &#8212; Thermo format</code></dt>
<dt><code>tmol &#8212; TurboMole Coordinate format</code></dt>
<dt><code>txyz &#8212; Tinker MM2 format [Write-only]</code></dt>
<dt><code>unixyz &#8212; UniChem XYZ format</code></dt>
<dt><code>vmol &#8212; ViewMol format</code></dt>
<dt><code>xed &#8212; XED format [Write-only]</code></dt>
<dt><code>xml &#8212; General XML format [Read-only]</code></dt>
<dt><code>xyz &#8212; XYZ cartesian coordinates format</code></dt>
<dt><code>yob &#8212; YASARA.org YOB format</code></dt>
<dt><code>zin &#8212; ZINDO input format [Write-only]</code></dt>
</dl>
<h2>FORMAT OPTIONS</h2>
<p> Individual file formats may have additional formatting options. </p>
<p> Input format options are preceded by &#8216;a&#8217;, e.g. -as </p>
<p> Output format options are preceded by &#8216;x&#8217;, e.g. -xn </p>
<p> For further specific information and options, use -H&lt;format-type&gt; </p>
<p>&nbsp;e.g., -Hcml</p>
<h2>EXAMPLES</h2>
<p> Standard conversion: </p>
<blockquote><p><tt>&quot;babel -ixyz ethanol.xyz -opdb ethanol.pdb&quot;</tt></p></blockquote>
<p> Conversion from a SMI file in STDIN to a Mol2 file written to STDOUT: </p>
<blockquote><p><tt>&quot;babel -ismi -omol2&quot;</tt></p></blockquote>
<p> Split a multi-molecule file into new1.smi, new2.smi, etc.: </p>
<blockquote><p><tt>&quot;babel infile.mol new.smi -m&quot;</tt></p></blockquote>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/1-obenergy/">obenergy</a>(1), <a href="/docs/linux/man/1-obfit/">obfit</a>(1), <a href="/docs/linux/man/1-obgrep/">obgrep</a>(1), <a href="/docs/linux/man/1-obminimize/">obminimize</a>(1), <a href="/docs/linux/man/1-obprop/">obprop</a>(1), <a href="/docs/linux/man/1-obrotate/">obrotate</a>(1), <a href="/docs/linux/man/1-obrotamer/">obrotamer</a>(1). The web pages for Open Babel can be found at: &lt;<code><a rel="nofollow" href="http://openbabel.org/">http://openbabel.org/</a></code>&gt;</p>
<h2>AUTHORS</h2>
<p> An -nosplit A cast of many, including the currrent maintainers An Geoff Hutchison , An Chris Morley , An Michael Banck , and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see &lt;<code><a rel="nofollow" href="http://openbabel.org/wiki/THANKS">http://openbabel.org/wiki/THANKS</a></code>&gt;</p>
<h2>COPYRIGHT</h2>
<p> Copyright (C) 1998-2001 by OpenEye Scientific Software, Inc.<br/>
 Some portions Copyright (C) 2001-2007 by Geoffrey R. Hutchison </p>
<p>&nbsp;This program is free software;&nbsp;you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License. </p>
<p>&nbsp;This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details. </p>
