---

title: "mkdssp(1)"
name: "mkdssp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkdssp/"
description: "mkdssp – Assign secondary structure to proteins"
---

<p>mkdssp – Assign secondary structure to proteins</p> <h2>SYNOPSIS</h2>
<pre><code>mkdssp [OPTION] input [output]</code></pre><h2>DESCRIPTION</h2>
<p>The DSSP program was designed by Wolfgang Kabsch and Chris Sander to standardize secondary structure assignment. DSSP is a database of secondary structure assignments (and much more) for all protein entries in the Protein Data Bank (PDB). mkdssp is the program that calculates DSSP entries from PDB entries. mkdssp does <b>not</b> predict secondary structure.</p>
<p>The original DSSP program wrote output in a fixed format, this version by default writes annotated mmCIF files, storing the secondary structure information in the _struct_conf category.</p>
<p>Since version 4.0 the mkdssp program also assigns PPII helices.</p> <h2>OPTIONS</h2>
<p>The input file can be either mmCIF or PDB format and the file may be gzip compressed. Note that input files must be formatted correctly. E.g. PDB files must have a CRYST1 record. More info: https://www.wwpdb.org/documentation/file-format-content/format33/sect8.html#CRYST1</p>
<p>The output is optional, if omitted the output is written to <i>stdout</i>. If the name of the output file ends with either <i>.gz</i> or <i>.bz2</i> the output is compressed accordingly.</p>
<dl> 
<dt><b>--output-format</b>=[dssp|mmcif]</dt> 
<dd>If an output file is specified, the extension of the filename is used to choose to output format, but if it is unclear, mmcif is the default. Use this option to force output in either the old fixed column DSSP format or the new annotated mmCIF format.</dd> 
<dt><b>--no-dssp-categories</b></dt> 
<dd>When writing mmCIF files, suppress the output of all dssp_ categories.</dd> 
<dt><b>--min-pp-stretch</b></dt> 
<dd>This option can be used to define the minimal number of residues with PHI/PSI angles within the range required to assing a PP helix.</dd> 
<dt><b>--write-other</b></dt> 
<dd>By default the new format does not write the structure information for OTHER. Use this flag to change that.</dd> 
<dt><b>--components</b></dt> 
<dd>The knowledge of compounds is loaded from the CCD file <i>components.cif</i> that should have been installed by <i>libcifpp</i>. You can override that file by using this option.</dd> 
<dt><b>--extra-compounds</b></dt> 
<dd>As an addition to the standard <i>components.cif</i> file, you can add more files using this option. Files should be either in CCD format or should be CCP4 restraints files.</dd> 
<dt><b>--mmcif-dictionary</b></dt> 
<dd>The default mmCIF dictionary file is installed by the <i>libcifpp</i> library but you can override it using this option.</dd>
</dl> <h2>DETAILS</h2>
<p>The DSSP algorithm assings secondary structure based on the energy calculated for H-bonds. <br/> <b>Table 1. Secondary Structures recognized</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>DSSP Code</b></td> <td style="text-align: center;"><b>mmCIF Code</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td>H</td> <td>HELX_RH_AL_P</td> <td>Alphahelix</td> </tr> <tr> <td>B</td> <td>STRN</td> <td>Betabridge</td> </tr> <tr> <td>E</td> <td>STRN</td> <td>Strand</td> </tr> <tr> <td>G</td> <td>HELX_RH_3T_P</td> <td>Helix_3</td> </tr> <tr> <td>I</td> <td>HELX_RH_PI_P</td> <td>Helix_5</td> </tr> <tr> <td>P</td> <td>HELX_LH_PP_P</td> <td>Helix_PPII</td> </tr> <tr> <td>T</td> <td>TURN_TY1_P</td> <td>Turn</td> </tr> <tr> <td>S</td> <td>BEND</td> <td>Bend</td> </tr> <tr> <td>' ' (space)</td> <td>OTHER</td> <td>Loop</td> </tr>
</table> <h2>BUGS</h2>
<p>The mmCIF format currently lacks a lot of information that was available in the old format like information about the bridge pairs or the span of the various helices recognized. Also the accessibility information is left out.</p>
<p>If you think this information should be part of the output, please contact the author.</p> <h2>AUTHOR</h2>
<p>Written by Maarten L. Hekkelman &lt;maarten@hekkelman.com&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/PDB-REDO/dssp/issues</p>
