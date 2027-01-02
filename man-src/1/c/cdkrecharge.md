---
title: "cdkrecharge(1)"
name: "cdkrecharge"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdkrecharge/"
description: "cdkrecharge – adjust charges in SMILES"
---

<p>cdkrecharge – adjust charges in SMILES</p> <h2>DESCRIPTION</h2>
<p>Redistribute charges on haloanions so that charge is placed on central atom, not on periferal halogen atoms; e.g. '[B](F)(F)(F)[F-]' is transformed to '[B-](F)(F)(F)F'.</p>
<p>USAGE</p>
<dl> 
 
<dd>cdkrecharge &lt; input.smi cdkrecharge inputs*.smi</dd>
</dl> <h3>OPTIONS:</h3>
<p><b>-k</b>, <b>--kekulise</b></p>
<dl> 
 
<dd>Attempt to &quot;kekulise&quot; aromatic smiles (default)</dd>
</dl>
<p><b>-k-</b>, <b>--dont-kekulise</b>, <b>--do-not-kekulise</b></p>
<dl> 
 
<dd>Do not &quot;kekulise&quot; aromatic smiles, leave input as it is</dd>
</dl>
<p><b>--smiles</b> c1ccccc1</p>
<dl> 
 
<dd>Specify SMILES string to redistribute charges instead of reading input files</dd>
</dl>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print program version and exit</dd> 
<dt><b>--help</b></dt> 
<dd>Print short help message (this message) and exit</dd>
</dl>
