---
title: "indigo-cano(1)"
name: "indigo-cano"
section: "1"
letter: "i"
url: "/docs/linux/man/1-indigo-cano/"
description: "indigo-cano – produce canonical SMILES or layered code for molecules in MOL or SDF format"
---

<p>indigo-cano – produce canonical SMILES or layered code for molecules in MOL or SDF format</p>
 <h2>SYNOPSIS</h2>
<p>indigo-cano filename.{mol,rdf,rdf.gz,sdf,sdf.gz,smi} [parameters]</p><p>indigo-cano - SMILES [parameters]</p><h2>DESCRIPTION</h2>
<p><b>indigo-cano</b> is used to produce canonical SMILES or layered code for molecules in MOL or SDF format.</p>
 <h2>OPTIONS</h2>
<p><b>indigo-cano</b> expects a file or SMILES code on the standard input, which then might be followed by one or more of the following parameters.</p>
<dl> 
<dt><b>-smiles</b></dt> 
<dd>Output canonical SMILES (default)</dd> 
<dt><b>-layered</b></dt> 
<dd>Output canonical layered code</dd> 
<dt><b>-id </b><i>&lt;string&gt;</i></dt> 
<dd>ID field with the given name in an SDF file</dd> 
<dt><b>-no-arom</b></dt> 
<dd>Do not aromatize molecules</dd> 
<dt><b>-no-tetrahedral</b></dt> 
<dd>Ignore tetrahedral stereocenters</dd> 
<dt><b>-no-cistrans</b></dt> 
<dd>Ignore cis-trans bonds information  </dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>indigo-cano infile.sdf</b>
<b>indigo-cano infile.sdf.gz -id molregno &gt; results.txt</b>
<b>indigo-cano infile.smi -layered -no-cistrans</b>
<b>indigo-cano - 'NC1C=CC(O)=CC=1'</b></pre>
 <h2>AUTHOR</h2>
<p>This manual page was written by Daniel Leidert &lt;dleidert@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
