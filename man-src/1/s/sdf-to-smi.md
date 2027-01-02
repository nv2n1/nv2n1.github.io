---
title: "sdf-to-smi(1)"
name: "sdf-to-smi"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdf-to-smi/"
description: "sdf-to-smi – convert SDF to SMILES"
---

<p>sdf-to-smi – convert SDF to SMILES</p> <h2>DESCRIPTION</h2>
<p>USAGE</p>
<dl> 
 
<dd>sdf-to-smi [&lt;args&gt;] [&lt;files&gt;]</dd>
</dl>
<p>DESCRIPTION</p>
<dl> 
 
<dd>sdf-to-smi converts SDF files into SMILES.</dd>
</dl>
<p>OPTIONS</p>
<dl> 
<dt><b>--convert-type-8-bonds-to-covalent</b></dt> 
<dd>convert all type 8 bonds to single covalent bonds</dd> 
<dt><b>--no-adjust-charges</b></dt> 
<dd>do not adjust atom charges when converting type 8 bonds</dd> 
<dt><b>--no-estimate-attached-hydrogens</b></dt> 
<dd>do not estimate the number of attached hydrogens</dd> 
<dt><b>--ignore-flat-tetrahedra</b></dt> 
<dd>when considering tetrahedral chiral centers, ignore flat tetrahedra (based on volume threshold) [default]</dd> 
<dt><b>--require-tetrahedral-angles</b></dt> 
<dd>when considering tetrahedral chiral centers, ignore tetrahedra with average bond angle far from 109.5 degrees</dd> 
<dt><b>--planarity-threshold</b> NUM</dt> 
<dd>planarity volume threshold in cubic angstroms; tetrahedra with chiral volume less or equal to the given one will be understood as flat [default: 1e-06]</dd> 
<dt><b>--normalise-vectors</b></dt> 
<dd>normalise vectors used for chiral volume calculation</dd> 
<dt><b>--aromatisation-method</b> STR</dt> 
<dd>Method used to mark aromatic atoms and bonds. Supported methods: 'Huckel': marks flat rings as aromatic after ensuring they follow H??ckel's rule as implemented in Chemistry::Ring. 'electron-cycles': marks flat rings as aromatic following Richard L. Apodaca's electron cycle-based approach (slow for large conjugated systems). 'external-list': uses aromaticity defined using <b>--aromatic-atoms</b> or <b>--aromatic-bonds</b> options.</dd> 
<dt><b>--aromatic-atoms</b> STR</dt> 
<dd>comma-separated list of 1-based aromatic atom numbers to be consulted during aromaticity detection. Implies <b>--aromatisation-method</b> 'external-list'.</dd> 
<dt><b>--aromatic-bonds</b> STR</dt> 
<dd>comma-separated list of bonds, expressed as dash-separated pairs of 1-based aromatic atom numbers. The list is consulted during aromaticity detection. Implies <b>--aromatisation-method</b> 'external-list'.</dd> 
<dt><b>--mark-square-planar-centers</b></dt> 
<dd>mark chirality in square planar centers</dd> 
<dt><b>--no-generate-racemates</b></dt> 
<dd>do not attempt to fully represent racemates in non-Sohncke space groups</dd> 
<dt><b>--remove-excess-stereochemistry</b></dt> 
<dd>remove excess stereochemistry settings (experimental)</dd> 
<dt><b>--help</b></dt> 
<dd>print usage message and exit</dd>
</dl>
