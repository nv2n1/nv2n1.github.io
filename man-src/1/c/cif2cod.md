---
title: "cif2cod(1)"
name: "cif2cod"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif2cod/"
description: "cif2cod – parse a CIF file, prepare a COD database table entry from it."
---

<p>cif2cod – parse a CIF file, prepare a COD database table entry from it.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif2cod --options input.cif inputs*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Parse a CIF file, prepare a COD database table entry from it.</p>
 <h2>OPTIONS</h2>
<p>-C, --cod-number 1000000 <br/> Use the specified number, 1000000 in this example, as <br/> a COD number for this structure; do not take the number <br/> from the data block name.</p>

<p>-c, --always-continue <br/> Continue processing and return successful return status <br/> even if errors are diagnosed.</p>
<p>-c-, --always-die <br/> Stop and return error status if errors are diagnosed.</p>

<p>-h, --print-header <br/> Print header with data column names at the first line <br/> for CSV output format. Default.</p>
<p>-h-, --no-print-header, --dont-print-header <br/> Do not print column names on the first (header) line <br/> for CSV output format.</p>

<p>-k, --keywords <br/> Print values in separate lines prefixed with keywords.</p>

<p>--include-keywords-with-undefined-values <br/> Print the keyword line with an empty value even if the <br/> value is undefined.</p>
<p>--exclude-keywords-with-undefined-values <br/> Do not print the keyword line at all if the value is <br/> undefined. Default.</p>

<p>--use-attached-hydrogens <br/> Include number of implicit hydrogen atoms, specified <br/> using the _atom_site_attached_hydrogens data item, into <br/> the formula sum. Default.</p>
<p>--no-use-attached-hydrogens,</p>
<p>--dont-use-attached-hydrogens,</p>
<p>--ignore-attached-hydrogens <br/> Ignore number of implicit hydrogen atoms, specified <br/> using the _atom_site_attached_hydrogens data item, in <br/> calculation of the formula sum.</p>

<p>--reformat-space-group <br/> Correct the formatting of Hermann-Mauguin space group <br/> symbol.</p>
<p>--no-reformat-space-group,</p>
<p>--dont-reformat-space-group,</p>
<p>--leave-space-group <br/> Do not correct the formatting of Hermann-Mauguin <br/> space group symbol. Default.</p>

<p>--use-datablocks-without-coordinates,</p>
<p>--use-all-datablocks <br/> Do not filter out data blocks without coordinates.</p>
<p>--no-use-datablocks-without-coordinates,</p>
<p>--do-not-use-datablocks-without-coordinates,</p>
<p>--dont-use-datablocks-without-coordinates,</p>
<p>--skip-datablocks-without-coordinates <br/> Filter out data blocks without coordinates. Default.</p>

<p>--require-only-doi <br/> Do not require all bibliographic details (authors, <br/> journal name, title, year, volume and first page of <br/> the publication) to be present if publication DOI is <br/> specified.</p>
<p>--require-full-bibliography <br/> Require author names, journal name, volume, publication <br/> title, year and first page to be present. Default.</p>

<p>--columns file,flags,Robs</p>
<p>--columns &quot;file flags Robs&quot; <br/> Print only columns specified in this option.</p>

<p>--validate-by-schema doc/CODDictionary.xml <br/> Validate the output by supplied XML schema, where the <br/> SQL data types are given in the following manner:</p>
<p> <br/> &lt;CODDictionary&gt; <br/> &lt;CODParameter name=&quot;file&quot;&gt; <br/> &lt;SQLDataType&gt;mediumint(7) unsigned&lt;/SQLDataType&gt; <br/> ... <br/> &lt;/CODParameter&gt; <br/> &lt;/CODDictionary&gt;</p>

<p>--continue-on-errors <br/> Do not terminate script if errors are raised.</p>
<p>--die-on-errors,</p>
<p>--no-continue-on-errors,</p>
<p>--do-not-continue-on-errors,</p>
<p>--dont-continue-on-errors,</p>
<p>--exit-on-errors <br/> Terminate script immediately if errors are raised. Default.</p>
<p>--continue-on-warnings <br/> Do not terminate script if warnings are raised. Default.</p>
<p>--die-on-warnings <br/> Terminate script immediately if warnings are raised.</p>
<p>--continue-on-notes <br/> Do not terminate script if notes are raised. Default.</p>
<p>--die-on-notes <br/> Terminate script immediately if notes are raised.</p>

<p>--use-perl-parser <br/> Use the Perl parser for parsing CIFs.</p>
<p>--use-c-parser <br/> Use the faster C parser for parsing CIFs. Default.</p>

<p>--cif-input <br/> Use CIF format for input. Default.</p>
<p>--json-input <br/> Use JSON format for input.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif2cod bugs using e-mail: cod-bugs@ibt.lt</p>
