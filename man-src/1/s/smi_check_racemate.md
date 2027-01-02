---
title: "smi_check_racemate(1)"
name: "smi_check_racemate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smi_check_racemate/"
description: "smi_check_racemate – output chirality status for SMILES"
---

<p>smi_check_racemate – output chirality status for SMILES</p> <h2>DESCRIPTION</h2>
<p>USAGE</p>
<dl> 
 
<dd>smi_check_racemate [&lt;args&gt;] [&lt;files&gt;]</dd>
</dl>
<p>DESCRIPTION</p>
<dl> 
 
<dd>smi_check_racemate reads in files with SMILES descriptors and outputs whether they qualify as racemates or not.</dd>
</dl>
<p>OPTIONS</p>
<dl> 
<dt><b>--ignore-labile-hydrogens</b></dt> 
<dd>remove hydrogens from N-H and O-H groups</dd> 
<dt><b>--check-isomorphism</b></dt> 
<dd>perform an extra isomorphism check on molecular entities detected as isomorphic by comparing their canonical representations</dd> 
<dt><b>--help</b></dt> 
<dd>print usage message and exit</dd>
</dl>
