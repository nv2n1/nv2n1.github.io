---
title: "pmg(1)"
name: "pmg"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmg/"
description: "pmg – pymatgen"
---

<p>pmg – pymatgen</p> <h2>DESCRIPTION</h2>
<p>usage: pmg [-h] {config,analyze,query,plot,structure,view,diff,potcar} ...</p>
<p>pmg is a convenient script that uses pymatgen to perform many analyses, plotting and format conversions. This script works based on several subcommands with their own options. To see the options for the sub-commands, type &quot;pmg sub-command <b>-h</b>&quot;.</p> <h3>positional arguments:</h3>
<dl> 
 
<dd>{config,analyze,query,plot,structure,view,diff,potcar}</dd>
</dl>
<dl> 
<dt>config</dt> 
<dd>Tools for configuring pymatgen, e.g., potcar setup, modifying .pmgrc.yaml configuration file.</dd> 
<dt>analyze</dt> 
<dd>Vasp calculation analysis tools.</dd> 
<dt>query</dt> 
<dd>Search for structures and data from the Materials Project.</dd> 
<dt>plot</dt> 
<dd>Plotting tool for DOS, CHGCAR, XRD, etc.</dd> 
<dt>structure</dt> 
<dd>Structure conversion and analysis tools.</dd> 
<dt>view</dt> 
<dd>Visualize structures</dd> 
<dt>diff</dt> 
<dd>Diffing tool. For now, only INCAR supported.</dd> 
<dt>potcar</dt> 
<dd>Generate POTCARs</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl>
<p>Version: 2020.12.18</p>
