---
title: "cif_cod_numbers(1)"
name: "cif_cod_numbers"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_cod_numbers/"
description: "cif_cod_numbers – find COD numbers for the CIF files in given directories of file lists."
---

<p>cif_cod_numbers – find COD numbers for the CIF files in given directories of file lists.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_cod_numbers --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Find COD numbers for the CIF files in given directories of file lists.</p>
 <h2>OPTIONS</h2>
<p>--platform 'SQLite' <br/> Use the SQL database platform 'SQLite' to query structures <br/> (default: 'mysql').</p>

<p>-d, --database cod <br/> Use database &quot;cod&quot; to query for structures.</p>

<p>-h, --host www.crystallography.net</p>
<p>-s, --server www.crystallography.net <br/> Query COD database on the host 'www.crystallography.net'.</p>

<p>-l, --localhost <br/> Use database server on the localhost to query the <br/> COD database.</p>

<p>-p, --port 3306 <br/> Use the specified port to query structures <br/> (default: 3306).</p>

<p>-t, --table data <br/> Use SQL table &quot;data&quot; to query for structures.</p>

<p>-u, --user cod_reader <br/> Use user name &quot;cod_reader&quot; to access the COD database. <br/> This user should have at least the SELECT privilege, <br/> i.e. should be able to read the COD database without <br/> supplying a password.</p>

<p>--password <br/> Use the specified password to connect (default: '').</p>

<p>-P, --print-datablock-name <br/> Print data block name as the fifth column.</p>
<p>-P-, --no-print-datablock-name, --dont-print-datablock-name <br/> Do not print data block names (default).</p>

<p>-S, --series 9 <br/> Check only COD entries starting with 9 (so called 9* series). <br/> Default: check the whole COD database. Set series to <br/> &quot;&quot; (empty string) to restore the default behaviour.</p>

<p>--max-cell-length-difference 0.5 <br/> Maximum difference of unit cell lengths allowed <br/> for entries regarded as the same, in angstroms <br/> (default: 0.5).</p>

<p>--max-cell-angle-difference 1.2 <br/> Maximum difference of unit cell angles allowed for <br/> entries regarded as the same, in angstroms <br/> (default: 1.2).</p>

<p>--check-bibliography <br/> Only CIFs that have different bibliography data are <br/> declared different if all other parameters match <br/> CIFs with missing bibliographies are assumed to <br/> have matching bibliographies (default).</p>
<p>--no-check-bibliography, --dont-check-bibliography <br/> Ignore bibliographic data of all CIFs; thus even files <br/> with different bibliographies will be regarded the same <br/> if their cells, chemical formulae and measurement <br/> conditions match.</p>

<p>--use-sigma, --no-ignore-sigma, --dont-ignore-sigma <br/> Use standard deviations (sigmas) when comparing unit <br/> cell constants (default).</p>
<p>--no-use-sigma, --dont-use-sigma, --ignore-sigma <br/> Ignore standard deviations (sigmas) when comparing unit <br/> cell constants.</p>

<p>--check-sample-history <br/> Only CIFs that have different sample history data <br/> (as recorded in the _exptl_crystal_thermal_history <br/> and _exptl_crystal_pressure_history tags) are declared <br/> different if all other parameters match.</p>
<p>--no-check-sample-history,</p>
<p>--dont-check-sample-history,</p>
<p>--disregard-sample-history <br/> Ignore sample history of all CIFs; thus even files <br/> with different sample histories will be regarded the <br/> same if their cells, chemical formulae and measurement <br/> conditions match (default).</p>

<p>--check-compound-source <br/> Only CIFs that have different compound source <br/> (as recorded in the _chemical_compound_source) <br/> are declared different if all other parameters <br/> match.</p>
<p>--no-check-compound-source,</p>
<p>--dont-check-compound-source,</p>
<p>--disregard-compound-source <br/> Ignore compound source of all CIFs; thus even files <br/> with different compound sources will be regarded the <br/> same if other conditions match (default).</p>

<p>--use-attached-hydrogens <br/> Include number of implicit hydrogens, specified using <br/> _atom_site_attached_hydrogens tag, into the formula <br/> sum (default).</p>
<p>--no-use-attached-hydrogens,</p>
<p>--dont-use-attached-hydrogens,</p>
<p>--ignore-attached-hydrogens <br/> Ignore number of implicit hydrogens, specified using <br/> _atom_site_attached_hydrogens tag, in calculation of <br/> the formula sum.</p>

<p>--use-perl-parser <br/> Use the Perl-only CIF parser.</p>
<p>--use-c-parser <br/> Use the speed-optimised C/Perl parser (default).</p>

<p>--cif-input <br/> Use CIF format for input (default).</p>
<p>--json-input <br/> Use JSON format for input.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_cod_numbers bugs using e-mail: cod-bugs@ibt.lt</p>
