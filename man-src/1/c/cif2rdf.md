---
title: "cif2rdf(1)"
name: "cif2rdf"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif2rdf/"
description: "cif2rdf – parse a CIF file and describe its properties in RDF format."
---

<p>cif2rdf – parse a CIF file and describe its properties in RDF format.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif2rdf --options input.cif inputs*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Parse a CIF file and describe its properties in RDF format.</p>
 <h2>OPTIONS</h2>
<p>-C, --cod-number 1000000 <br/> Use the specified number, 1000000 in this example, as <br/> a COD number for this structure; do not take the number <br/> from the data block name.</p>

<p>-c, --always-continue <br/> Continue processing and return successful return status <br/> even if errors are diagnosed.</p>
<p>-c-, --always-die <br/> Stop and return error status if errors are diagnosed.</p>

<p>--use-attached-hydrogens <br/> Include number of implicit hydrogens, specified using <br/> _atom_site_attached_hydrogens tag, into the formula <br/> sum (default).</p>
<p>--no-use-attached-hydrogens,</p>
<p>--dont-use-attached-hydrogens,</p>
<p>--ignore-attached-hydrogens <br/> Ignore number of implicit hydrogens, specified using <br/> _atom_site_attached_hydrogens tag, in calculation of <br/> the formula sum.</p>

<p>--reformat-space-group <br/> Correct the formatting of Hermann-Mauguin symmetry <br/> space group symbol.</p>
<p>--no-reformat-space-group,</p>
<p>--dont-reformat-space-group,</p>
<p>--leave-space-group <br/> Do not correct the formatting of Hermann-Mauguin <br/> symmetry space group symbol (default).</p>

<p>--use-datablocks-without-coordinates,</p>
<p>--use-all-datablocks <br/> Do not filter out data blocks without coordinates.</p>
<p>--no-use-datablocks-without-coordinates,</p>
<p>--do-not-use-datablocks-without-coordinates,</p>
<p>--dont-use-datablocks-without-coordinates,</p>
<p>--skip-datablocks-without-coordinates <br/> Filter out data blocks without coordinates (default).</p>

<p>--require-only-doi <br/> Do not require all bibliographic details (authors, <br/> journal name, title, year, volume and first page of <br/> the publication) to be present if publication DOI is <br/> specified.</p>
<p>--require-full-bibliography <br/> Require author names, journal name, volume, publication <br/> title, year and first page to be present (default).</p>

<p>--columns file,flags,Robs</p>
<p>--columns &quot;file flags Robs&quot; <br/> Print only columns specified in this option.</p>

<p>--vocabulary-namespace cod <br/> Use vocabulary namespace &quot;cod&quot; to prefix properties <br/> native to the queried database.</p>

<p>--vocabulary-url-prefix http://www.crystallography.net/cod/doc/rdf/ <br/> Specify URL prefix for database's native namespace.</p>

<p>--prefix, --db-url-prefix http://www.crystallography.net/cod/ <br/> Specify URL prefix for all objects in the queried database.</p>

<p>--postfix, --db-url-postfix .html <br/> Specify URL postfix for all objects in the queried database.</p>

<p>--split-author-names <br/> Split author names in internal database representation at <br/> semicolons (';') to produce RDF-parsable list of author names. <br/> Each author in such list is marked with &quot;author&quot; property <br/> instead of &quot;authors&quot;, which is used for non-split value <br/> (default).</p>
<p>--no-split-author-names, --dont-split-author-names <br/> Make no assumptions about internal database representation <br/> of author list.</p>

<p>--xml-output <br/> Output RDF in XML carrier format (default).</p>
<p>--n3-output <br/> Output RDF in N3 (Notation3) carrier format.</p>
<p>--turtle-output <br/> Output RDF in Turtle carrier format.</p>
<p>--ntriples-output, --n-triples-output <br/> Output RDF in N-Triples carrier format.</p>

<p>--replace-utf-codepoints-from <br/> Replace Unicode code points starting at specified <br/> point with carrier format-specific entities.</p>
<p>--no-replace-utf-codepoints, --dont-replace-utf-code-points <br/> Leave Unicode code points unescaped (default).</p>

<p>--html-utf-escapes <br/> Escape Unicode code points using HTML hexadecimal <br/> format corresponding to '&amp;#x%04X;' formatted string <br/> (default).</p>
<p>--internal-utf-escapes <br/> Escape Unicode code points using internal format <br/> corresponding to '\u%04X' formatted string.</p>
<p>--utf-escape-format <br/> Escape Unicode code points using format <br/> corresponding to the provided formatted string.</p>

<p>--no-header <br/> Skip header of corresponding format. May be useful <br/> for generation of catenable output.</p>
<p>--no-footer <br/> Skip footer of corresponding format. May be useful <br/> for generation of catenable output.</p>

<p>--only-header <br/> Print header of corresponding format and exit.</p>
<p>--only-footer <br/> Print footer of corresponding format and exit.</p>

<p>--continue-on-errors <br/> Do not terminate script if errors are raised.</p>
<p>--die-on-errors,</p>
<p>--no-continue-on-errors,</p>
<p>--do-not-continue-on-errors,</p>
<p>--dont-continue-on-errors,</p>
<p>--exit-on-errors <br/> Terminate script immediately if errors are raised (default).</p>
<p>--continue-on-warnings <br/> Do not terminate script if warnings are raised (default).</p>
<p>--die-on-warnings <br/> Terminate script immediately if warnings are raised.</p>
<p>--continue-on-notes <br/> Do not terminate script if notes are raised (default).</p>
<p>--die-on-notes <br/> Terminate script immediately if notes are raised.</p>

<p>--use-perl-parser <br/> Use the Perl parser for parsing CIFs.</p>
<p>--use-c-parser <br/> Use the faster C parser for parsing CIFs (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif2rdf bugs using e-mail: cod-bugs@ibt.lt</p>
