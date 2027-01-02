---
title: "cif_fix_values(1)"
name: "cif_fix_values"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_fix_values/"
description: "cif_fix_values – correct various CIF file values and output the made changes into the standard I/O streams. The script is capable of making these corrections: - Converting temperature from degrees Celsius to kelvins..."
---

<p>cif_fix_values – correct various CIF file values and output the made changes into the standard I/O streams. The script is capable of making these corrections: - Converting temperature from degrees Celsius to kelvins, removing temperature units of measurement, processing other undefined temperature values; - Fixing misspelled values by using the provided replacement value file; - Fixing enumeration values in CIF file against CIF dictionaries; - Correcting values of '_exptl_crystal_density_meas' data item. All described corrections are enabled by default, but can be disabled by prefixing the corresponding options by '--do-not', '--dont' or '--no' (for example, '--no-fix-temperature').</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_fix_values --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Correct various CIF file values and output the made changes into the standard I/O streams. The script is capable of making these corrections: - Converting temperature from degrees Celsius to kelvins, removing temperature units of measurement, processing other undefined temperature values; - Fixing misspelled values by using the provided replacement value file; - Fixing enumeration values in CIF file against CIF dictionaries; - Correcting values of '_exptl_crystal_density_meas' data item.</p>
<p>All described corrections are enabled by default, but can be disabled by prefixing the corresponding options by '--do-not', '--dont' or '--no' (for example, '--no-fix-temperature').</p>
 <h2>OPTIONS</h2>
<p>--fix-temperature <br/> Corrects temperature values which have units specified <br/> or converts between degrees Celsius and kelvins. <br/> Changes 'room/ambiante temperature' to the appropriate <br/> numeric value. Changes other undefined values <br/> ('none', 'not given') to '?' symbol.</p>

<p>--fix-misspelled replacement_value.lst <br/> Corrects misspelled values in the CIF file. Provide a file <br/> for the check.</p>

<p>--fix-dois <br/> Removes URL or DOI: prefixes from values of DOI data <br/> items.</p>

<p>--fix-enums <br/> Corrects enumeration values in the CIF against CIF <br/> dictionaries. Provide dictionaries using option <br/> --dictionaries (or -d), otherwise script uses a <br/> built-in table derived from the CIF Core dictionary.</p>

<p>--treat-as-set <br/> Treats certain enumeration values as set data type in <br/> the CIF against CIF dictionaries (default). Provide <br/> dictionaries using --dictionaries (or -d) option, otherwise <br/> script uses a built-in table derived from the CIF Core <br/> dictionary.</p>

<p>--fix-density-meas <br/> Corrects value of data item '_exptl_crystal_density_meas'. <br/> Values which are perceived as 'not measured' are changed <br/> to '?'. The correct units are deleted. The new data item <br/> is created if there are information about temperature.</p>

<p>--fix-weighting-scheme <br/> Changes the value of the data item '_refine_ls_weighting_scheme' <br/> to the value 'calc' if it contains details which seems to <br/> have a formula, and creates new data item <br/> '_refine_ls_weighting_details' to store that information. <br/> If value is equal to number one, then it is changed to <br/> the enumeration value 'unit'.</p>

<p>--fix-atom-sites-solution <br/> Corrects the most frequent mistakes in the values of <br/> data items '_atom_sites_solution_primary', <br/> '_atom_sites_solution_secondary' and <br/> '_atom_sites_solution_hydrogens'.</p>

<p>-d, --dictionaries 'cif_core.dic,cif_cod.dic' <br/> A list of CIF dictionary files (according to DDL1) <br/> to be used in CIF file validation. List elements <br/> are separated either by ',' or by ' '. To include <br/> dictionaries with filenames containing these symbols, <br/> the --add-dictionary option is used.</p>

<p>-D, --add-dictionary 'cif new dictionary.dic' <br/> Add additional CIF dictionary to the list.</p>

<p>--clear-dictionaries <br/> Remove all CIF dictionaries from the list.</p>

<p>--use-perl-parser</p>
<p>--use-c-parser <br/> Specify parser to parse CIF files (default: C parser).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_fix_values bugs using e-mail: cod-bugs@ibt.lt</p>
