---
title: "cdkdepict(1)"
name: "cdkdepict"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdkdepict/"
description: "cdkdepict – draw SVG image for SMILES"
---

<p>cdkdepict – draw SVG image for SMILES</p> <h2>DESCRIPTION</h2>
<p>Depict molecules given as SMILES strings in SVG, PDF PS (PostScript) or EPS (Encapsulated PS) formats.</p>
<p>USAGE</p>
<dl> 
 
<dd>cdkdepict &lt; input.smi cdkdepict inputs*.smi</dd>
</dl> <h3>OPTIONS:</h3>
<p><b>-a</b>, <b>--auto-kekulise</b></p>
<dl> 
 
<dd>Attempt to &quot;kekulise&quot; aromatic smiles, switch to non-kekulised representation if kekulisation fails (default)</dd>
</dl>
<p><b>-k</b>, <b>--kekulise</b></p>
<dl> 
 
<dd>Always &quot;kekulise&quot; aromatic smiles</dd>
</dl>
<p><b>-k-</b>, <b>--dont-kekulise</b>, <b>--do-not-kekulise</b></p>
<dl> 
 
<dd>Do not &quot;kekulise&quot; aromatic smiles, leave input as it is</dd>
</dl>
<p><b>--show-atom-numbers</b></p>
<dl> 
 
<dd>Display atom numbers in the output</dd>
</dl>
<p><b>--no-show-atom-numbers</b></p>
<dl> 
 
<dd>Do not display atom numbers in the output (default)</dd>
</dl>
<p><b>--smiles</b> c1ccccc1</p>
<dl> 
 
<dd>Specify SMILES string to depict instead of reading input files</dd>
</dl>
<p><b>-S</b>, <b>--svg-output</b> Produce SVG output</p>
<p><b>-E</b>, <b>--eps-output</b> Produce EPS output</p>
<p><b>-P</b>, <b>--pdf-output</b> Produce PDF output</p>
<p><b>--supported-formats</b></p>
<dl> 
 
<dd>List formats supported for a given input</dd>
</dl>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print program version and exit</dd> 
<dt><b>--help</b></dt> 
<dd>Print short help message (this message) and exit</dd>
</dl>
