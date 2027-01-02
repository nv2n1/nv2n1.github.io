---
title: "cif_fillcell(1)"
name: "cif_fillcell"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_fillcell/"
description: "cif_fillcell – generate symmetric atoms from a CIF file."
---

<p>cif_fillcell – generate symmetric atoms from a CIF file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_fillcell --options input.cif inputs*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Generate symmetric atoms from a CIF file.</p>
 <h2>OPTIONS</h2>
<p>--merge-special-positions <br/> Merge atoms that are located in special positions.</p>
<p>--no-merge-special-positions,</p>
<p>--dont-merge-special-positions <br/> Output unmerged special positions (default).</p>

<p>--supercell <br/> Build the 3x3x3 supercell by shifting atoms of the <br/> unit cell in all 3D directions.</p>
<p>--unit-cell, --no-supercell <br/> Only build the unit cell (default).</p>

<p>--output-cod-molecule-data-items <br/> Print _cod_molecule_* data items describing the <br/> transformations of atoms.</p>
<p>--no-output-cod-molecule-data-items,</p>
<p>--dont-output-cod-molecule-data-items <br/> Do not print _cod_molecule_* data items (default).</p>

<p>--use-c-parser <br/> Use the faster C parser for CIFs (default).</p>
<p>--use-perl-parser <br/> Use the Perl parser for parsing CIFs.</p>
<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_fillcell bugs using e-mail: cod-bugs@ibt.lt</p>
