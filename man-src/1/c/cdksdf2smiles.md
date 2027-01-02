---
title: "cdksdf2smiles(1)"
name: "cdksdf2smiles"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdksdf2smiles/"
description: "cdksdf2smiles – convert SDF to SMILES"
---

<p>cdksdf2smiles – convert SDF to SMILES</p> <h2>DESCRIPTION</h2>
<p>Convert SDF (MOL) files to SMILES strings.</p>
<p>USAGE</p>
<dl> 
 
<dd>cdksdf2smiles &lt; input.sdf cdksdf2smiles inputs*.sdf</dd>
</dl> <h3>OPTIONS:</h3>
<dl> 
<dt><b>-2</b>, <b>--mdl2000-input</b></dt> 
<dd>read MDL2000 format files (default)</dd> 
<dt><b>-3</b>, <b>--mdl3000-input</b></dt> 
<dd>read MDL3000 format files</dd>
</dl>
<p><b>--cdk-electron-donation-model</b></p>
<dl> 
 
<dd>use the CDK electron donation model (requires extra automatic atom type perception)</dd>
</dl>
<p><b>--daylight-electron-donation-model</b></p>
<dl> 
 
<dd>use the Daylight el. donation model (default)</dd>
</dl>
<dl> 
<dt><b>-a</b>, <b>--aromatic</b></dt> 
<dd>output &quot;aromatic&quot; SMILES</dd> 
<dt><b>-a-</b>,--not-aromatic</dt> 
<dd>output &quot;kekulised&quot; SMILES</dd>
</dl>
<p><b>-h</b>, <b>--suppress-hydrogens</b></p>
<dl> 
 
<dd>suppress explicit hydrogens (default)</dd>
</dl>
<p><b>-h-</b>, <b>--dont-suppress-hydrogens</b></p>
<dl> 
 
<dd>leave explicit hydrogens</dd>
</dl>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print program version and exit</dd> 
<dt><b>--help</b></dt> 
<dd>Print short help message (this message) and exit</dd>
</dl>
