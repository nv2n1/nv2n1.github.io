---
title: "cut_slc(1)"
name: "cut_slc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cut_slc/"
description: "cut_slc – cut_slc"
---

<p>cut_slc – cut_slc</p> <h2>SYNOPSIS</h2>
<pre><code>cut_slc stem.PRM new_stem range [prm_only]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<dl> 
<dt>stem.PRM</dt> 
<dd>- PRM file for coregistered image to be cut</dd> 
<dt>new_stem</dt> 
<dd>- stem for newly generated SLC and PRM file</dd> 
<dt>range</dt> 
<dd>- range to cut the SLC e.g. 500/1500/900/3600</dd>
</dl>
<p>Output: new_stem.PRM new_stem.SLC (old .LED file can still be used)</p>
<p>Usage: cut_slc stem.PRM new_stem range [prm_only]</p>
<dl> 
<dt>stem.PRM</dt> 
<dd>- PRM file for coregistered image to be cut</dd> 
<dt>new_stem</dt> 
<dd>- stem for newly generated SLC and PRM file</dd> 
<dt>range</dt> 
<dd>- range to cut the SLC e.g. 500/1500/900/3600</dd>
</dl>
<p>Output: new_stem.PRM new_stem.SLC (old .LED file can still be used)</p>
