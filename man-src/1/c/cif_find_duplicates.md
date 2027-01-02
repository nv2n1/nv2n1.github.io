---
title: "cif_find_duplicates(1)"
name: "cif_find_duplicates"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_find_duplicates/"
description: "cif_find_duplicates – find COD numbers for the .cif files in given directories of file lists."
---

<p>cif_find_duplicates – find COD numbers for the .cif files in given directories of file lists.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_find_duplicates --options my-cif-dir1/ my-cif-dir2/files*.cif COD-cif-dir/</code></pre><h2>DESCRIPTION</h2>
<p>Find COD numbers for the .cif files in given directories of file lists.</p>
 <h2>OPTIONS</h2>
<p>-c, --always-continue <br/> Continue processing and return successful return status <br/> even if errors are diagnosed.</p>
<p>-c-, --always-die <br/> Stop and return error status if errors are diagnosed.</p>

<p>--max-cell-length-difference 0.5 <br/> Maximum difference of unit cell lengths allowed for <br/> entries regarded as the same, in angstroms <br/> (default: 0.5).</p>

<p>--max-cell-angle-difference 1.2 <br/> Maximum difference of unit cell angles allowed for <br/> entries regarded as the same, in angstroms <br/> (default: 1.2).</p>

<p>--check-bibliography <br/> Only CIFs that have different bibliography data are <br/> declared different if all other parameters match. <br/> CIFs with missing bibliographies are assumed to have <br/> matching bibliographies (default).</p>
<p>--no-check-bibliography, --dont-check-bibliography <br/> Ignore bibliographic data of all CIFs; thus even files <br/> with different bibliographies will be regarded the same <br/> if their cells, chemical formulae and measurement <br/> conditions match.</p>

<p>--use-sigma, --dont-ignore-sigma, --no-ignore-sigma <br/> Use standard deviations (sigmas) when comparing unit <br/> cell constants (default).</p>
<p>--no-use-sigma, --dont-use-sigma, --ignore-sigma <br/> Ignore standard uncertainties (sigmas) when comparing <br/> unit cell constants.</p>

<p>--check-sample-history <br/> Only CIFs that have different sample history data <br/> (as recorded in the _exptl_crystal_thermal_history <br/> and _exptl_crystal_pressure_history tags) are declared <br/> different if all other parameters match.</p>
<p>--no-check-sample-history,</p>
<p>--dont-check-sample-history,</p>
<p>--disregard-sample-history <br/> Ignore sample history of all CIFs; thus even files <br/> with different sample histories will be regarded the <br/> same if their cells, chemical formulae and measurement <br/> conditions match (default).</p>

<p>--use-attached-hydrogens <br/> Include the number of implicit hydrogen atoms <br/> when calculating the summary chemical formula. <br/> Implicit hydrogen atoms are specified using <br/> the _atom_site_attached_hydrogens data item.</p>
<p>--no-use-attached-hydrogens,</p>
<p>--ignore-attached-hydrogens <br/> Ignore the number of implicit hydrogen atoms <br/> when calculating the summary chemical formula. <br/> Implicit hydrogen atoms are specified using <br/> the _atom_site_attached_hydrogens data item <br/> (default).</p>

<p>--continue-on-errors <br/> Do not terminate script if errors are raised.</p>
<p>--die-on-errors, --dont-continue-on-errors,</p>
<p>--do-not-continue-on-errors, --no-continue-on-errors <br/> Terminate script immediately if errors are raised (default).</p>
<p>--continue-on-warnings <br/> Do not terminate script if warnings are raised (default).</p>
<p>--die-on-warnings <br/> Terminate script immediately if warnings are raised.</p>
<p>--continue-on-notes <br/> Do not terminate script if notes are raised (default).</p>
<p>--die-on-notes <br/> Terminate script immediately if notes are raised.</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_find_duplicates bugs using e-mail: cod-bugs@ibt.lt</p>
