---
title: "indigo-deco(1)"
name: "indigo-deco"
section: "1"
letter: "i"
url: "/docs/linux/man/1-indigo-deco/"
description: "indigo-deco – molecule scaffold detection and R-group deconvolution"
---

<p>indigo-deco – molecule scaffold detection and R-group deconvolution</p>
 <h2>SYNOPSIS</h2>
<p>indigo-deco files [parameters]</p><p>indigo-deco -h</p><h2>DESCRIPTION</h2>
<p><b>indigo-deco</b> perfoms molecule scaffold detection and R-group deconvolution. Accepted formats are: Molfile, SDFile, RDFile, SMILES and CML.</p>
 <h2>OPTIONS</h2>
<p><b>indigo-deco</b> accepts the following parameters.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print help message</dd> 
<dt><b>-a</b></dt> 
<dd>Calculate approximate scaffold (default is exact)</dd> 
<dt><b>-s </b><i>&lt;file&gt;</i></dt> 
<dd>Write maximum found scaffold to molfile</dd> 
<dt><b>-S </b><i>&lt;file&gt;</i></dt> 
<dd>Write all found scaffolds to SD-file</dd> 
<dt><b>-l </b><i>&lt;file&gt;</i></dt> 
<dd>Do not calculate scaffold, but load it from file</dd> 
<dt><b>-sr </b><i>&lt;file&gt;</i></dt> 
<dd>Write scaffold with R-sites to a file</dd> 
<dt><b>-o </b><i>&lt;file&gt;</i></dt> 
<dd>Write resulting highlighted molecules to file</dd> 
<dt><b>-r </b><i>&lt;file&gt;</i></dt> 
<dd>Write resulting molecules with separated r-groups to file</dd> 
<dt><b>-na</b></dt> 
<dd>No aromatic consideration</dd> 
<dt><b>--</b></dt> 
<dd>Marks the end of options  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>indigo-deco *.mol -o hl.sdf -s scaf.sdf</b></dt> 
<dd>Read molecules from molfiles in the current directory, save maximum found scaffold to scaf.mol and save highlighted molecules to hl.sdf.</dd> 
<dt><b>indigo-deco structure.mol many.sdf -s scaf.mol -S allscafs.sdf -r rg.sdf</b></dt> 
<dd>Read one molecule from structure.mol and multiple molecules from many.sdf, save molecules with r-rgoups to rg.sdf and save all found scaffolds to allscafs.sdf.</dd> 
<dt><b>indigo-deco *.smi -d readyscaf.mol -o hl.sdf</b></dt> 
<dd>Read multiple molecules from every SMILES file in the current directory, read scaffold from readyscaf.mol and save highlighted molecules to hl.sdf.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Daniel Leidert &lt;dleidert@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
