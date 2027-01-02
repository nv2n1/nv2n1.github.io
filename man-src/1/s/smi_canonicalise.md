---
title: "smi_canonicalise(1)"
name: "smi_canonicalise"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smi_canonicalise/"
description: "smi_canonicalise – canonicalise SMILES"
---

<p>smi_canonicalise – canonicalise SMILES</p> <h2>DESCRIPTION</h2>
<p>USAGE</p>
<dl> 
 
<dd>smi_canonicalise [&lt;args&gt;] [&lt;files&gt;]</dd>
</dl>
<p>DESCRIPTION</p>
<dl> 
 
<dd>smi_canonicalise reads in files with SMILES descriptors and outputs them according to stable atom ordering established by Graph::Nauty. Moieties, if more than one, are ordered in lexicographic order.</dd>
</dl>
<p>OPTIONS</p>
<dl> 
<dt><b>--infer-hydrogens</b></dt> 
<dd>infer hydrogen atom counts according to valency rules [default]</dd> 
<dt><b>--no-infer-hydrogens</b></dt> 
<dd>do not infer hydrogen atom counts</dd> 
<dt><b>--aromatise</b></dt> 
<dd>aromatise Kekule structures (experimental)</dd> 
<dt><b>--no-aromatise</b></dt> 
<dd>do not attempt to aromatise [default]</dd> 
<dt><b>--aromatisation-method</b> STR</dt> 
<dd>Mark flat rings as aromatic. Two methods are supported: 'electron-cycles', which follows Richard L. Apodaca's electron cycle-based approach (default), 'Huckel', which aims to follow H??ckel's rule as implemented in Chemistry::Ring. 'external-list': uses aromaticity defined using <b>--aromatic-atoms</b> or <b>--aromatic-bonds</b> options.</dd> 
<dt><b>--aromatic-atoms</b> STR</dt> 
<dd>comma-separated list of 0-based aromatic atom numbers to be consulted during aromaticity detection. Implies <b>--aromatisation-method</b> 'external-list'.</dd> 
<dt><b>--aromatic-bonds</b> STR</dt> 
<dd>comma-separated list of bonds, expressed as dash-separated pairs of 0-based aromatic atom numbers. The list is consulted during aromaticity detection. Implies <b>--aromatisation-method</b> 'external-list'.</dd> 
<dt><b>--kekulise</b></dt> 
<dd>kekulise simple aromatic structures (experimental)</dd> 
<dt><b>--no-kekulise</b></dt> 
<dd>do not attempt to kekulise [default]</dd> 
<dt><b>--no-acyclic-aromatic-bonds</b></dt> 
<dd>convert acyclic aromatic bonds to single</dd> 
<dt><b>--canonicalise-haloanions</b></dt> 
<dd>canonicalise the representation of haloanions [default]</dd> 
<dt><b>--no-canonicalise-haloanions</b></dt> 
<dd>retain input representation of haloanions</dd> 
<dt><b>--canonicalise-nitro-groups</b></dt> 
<dd>canonicalise the representation of nitro groups by converting them from *-[N+]([O-])=O to *-N(=O)=O</dd> 
<dt><b>--no-canonicalise-nitro-groups</b></dt> 
<dd>retain input representation of nitro groups [default]</dd> 
<dt><b>--ignore-class</b></dt> 
<dd>ignore SMILES atom class in canonicalisation (useful for testing)</dd> 
<dt><b>--preserve-order</b></dt> 
<dd>preserve input order of molecular entities and atoms</dd> 
<dt><b>--random-order</b></dt> 
<dd>instead of canonical, output SMILES in random order (useful for testing)</dd> 
<dt><b>--help</b></dt> 
<dd>print usage message and exit</dd>
</dl>
