---
title: "cdksdf2inchi(1)"
name: "cdksdf2inchi"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdksdf2inchi/"
description: "cdksdf2inchi – convert SDF to InChI"
---

<p>cdksdf2inchi – convert SDF to InChI</p> <h2>DESCRIPTION</h2>
<p>Convert SDF (MOL) files to InChI or InChIKey strings.</p>
<p>USAGE</p>
<dl> 
 
<dd>cdksdf2inchi &lt; input.sdf cdksdf2inchi inputs*.sdf</dd>
</dl> <h3>OPTIONS:</h3>
<dl> 
<dt><b>-2</b>, <b>--mdl2000-input</b></dt> 
<dd>read MDL2000 format files (default)</dd> 
<dt><b>-3</b>, <b>--mdl3000-input</b></dt> 
<dd>read MDL3000 format files</dd>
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
