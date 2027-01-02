---
title: "cif_cell_contents(1)"
name: "cif_cell_contents"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_cell_contents/"
description: "cif_cell_contents – calculate cell contents from atom coordinates and symmetry information."
---

<p>cif_cell_contents – calculate cell contents from atom coordinates and symmetry information.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_cell_contents --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Calculate cell contents from atom coordinates and symmetry information.</p>
 <h2>OPTIONS</h2>
<p>-c, --continue-on-errors <br/> Keep processing subsequent data blocks even if one data <br/> block had fatal processing errors.</p>
<p>-c-, --die-on-errors, --no-continue-on-errors,</p>
<p>--dont-continue-on-errors, --do-not-continue-on-errors <br/> Terminate script immediately if some data block could <br/> not be processed (default).</p>

<p>--continue-on-warnings <br/> Do not terminate script if warnings are raised (default)</p>
<p>--die-on-warnings <br/> Terminate script immediately if warnings are raised</p>

<p>--continue-on-notes <br/> Do not terminate script if notes are raised (default)</p>
<p>--die-on-notes <br/> Terminate script immediately if notes are raised</p>

<p>-Z, --cell-formula-units-Z 1 <br/> Specify number of formula sum units in the unit cell. <br/> Default: taken from the input CIF if present, otherwise <br/> assumed to be 1.</p>

<p>--use-attached-hydrogens <br/> Include number of implicit hydrogens, specified using <br/> _atom_site_attached_hydrogens tag, into the formula <br/> sum (default).</p>
<p>--no-use-attached-hydrogens,</p>
<p>--dont-use-attached-hydrogens,</p>
<p>--ignore-attached-hydrogens <br/> Ignore number of implicit hydrogens, specified using <br/> _atom_site_attached_hydrogens tag, in calculation of <br/> the formula sum.</p>

<p>--assume-full-occupancies <br/> Assume that all atoms have full (1.0) occupancies.</p>
<p>--no-assume-full-occupancies,</p>
<p>--dont-assume-full-occupancies,</p>
<p>--use-original-occupancies <br/> Use original atom site occupancies, as given in CIF file <br/> (default).</p>

<p>--print-datablock-name <br/> Print data block name, tab-separated, before each formula.</p>
<p>--no-print-datablock-name,</p>
<p>--dont-print-datablock-name,</p>
<p>--do-not-print-datablock-name <br/> Do not print data block name (default).</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_cell_contents bugs using e-mail: cod-bugs@ibt.lt</p>
